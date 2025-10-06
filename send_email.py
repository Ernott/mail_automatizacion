import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import pandas as pd
from credentials import user_mail, user_password

def send_email(destinatario, usuario, asunto, mensaje): 
    with smtplib.SMTP('smtp.gmail.com', 587) as server: 
        server.starttls()
        server.login(user_mail, user_password)

        msg = MIMEMultipart()
        msg['From'] = usuario
        msg['Subject'] = asunto
        msg['To'] = ', '.join(destinatario) 
        msg.attach(MIMEText(mensaje))

        server.sendmail(user_mail, destinatario, msg.as_string())


if __name__ == '__main__':
    df = pd.read_csv('prospectos.csv' , delimiter=',')
    for indice, fila in df.iterrows(): 
        nombre = fila.loc['nombre']
        apellido = fila.loc['apellido']
        correo = fila.loc['correo']
        
        #send_email(
         #   usuario='Javier A. Carbone ',
          #  destinatario=[correo],
           # asunto='Oportunidad de Capitalización en línea en Hitpoly',
            #mensaje=f'Estimad@ {nombre} {apellido}, 👋 Soy Javier, asesor de ventas en Hitpoly.\n \n Estoy aquí para ayudarte a descubrir cómo nuestras soluciones pueden impulsar tus ganancias a través de trabajos en romoto. Me encantaría que tengamos una conversación para explorar cómo podemos colaborar y alcanzar tus objetivos financieros juntos. 💼🚀\n \n ¿Cuándo te gustaría que nos comuniquemos? Estoy disponible para adaptarme a tu horario y asegurarme de que esta conversación sea conveniente para ti. 📅⏰\n \n Espero con ansias la oportunidad de hablar contigo y explorar cómo podemos trabajar juntos para lograr el éxito financiero. ¡Hablemos pronto! 😊\n \n Saludos cordiales,\n Javier A. Carbone\n Asesor de Ventas en Hitpoly\n'
        #)
        print(f'Correo enviado a {nombre} {apellido} - {correo}')