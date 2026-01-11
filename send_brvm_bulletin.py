import requests
from bs4 import BeautifulSoup
import smtplib
from email.message import EmailMessage
from datetime import datetime
import os

BRVM_BULLETIN_COTE = "https://www.brvm.org/fr/marche/bulletin-officiel-de-la-cote"

EMAIL_SENDER = "badiadumatt523@gmail.com"
EMAIL_PASSWORD = "rthxfwdzaksrsnmm"
EMAIL_RECEIVER = ["badiadumatt523@gmail.com", "gbehibadia@gmail.com", "akossosteve26@gmail.com", "kouamenarcise86@gmail.com"]


def get_latest_bulletin():
    r = requests.get(BRVM_BULLETIN_COTE, verify=False)
    soup = BeautifulSoup(r.text, "html.parser")

    items = soup.find_all("a", string="Télécharger")

    if not items:
        print("Aucun bulletin trouvé.")
        return None

    first_link = items[0]
    pdf_url = first_link["href"]

    if pdf_url.startswith("/"):
        pdf_url = "https://www.brvm.org" + pdf_url

    return pdf_url


def download_pdf(url):
    filename = f"BRVM_Bulletin_Cote_{datetime.now().strftime('%Y%m%d')}.pdf"
    r = requests.get(url, verify=False)
    with open(filename, "wb") as f:
        f.write(r.content)
    return filename


def send_email(filepath):
    msg = EmailMessage()
    msg["Subject"] = "Bulletin Officiel de la Cote BRVM"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    msg.set_content("Bonjour,\n\nVoici le dernier Bulletin Officiel de la Cote publié par la BRVM.\n\nBonne journée.")

    with open(filepath, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename=os.path.basename(filepath))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.send_message(msg)

    print("📩 Email envoyé avec succès !")


def main():
    pdf_url = get_latest_bulletin()
    if not pdf_url:
        return

    print("Téléchargement du bulletin :", pdf_url)
    filepath = download_pdf(pdf_url)

    print("Envoi du mail...")
    send_email(filepath)


if __name__ == "__main__":
    main()
