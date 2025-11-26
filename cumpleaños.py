import os
import webbrowser

archivo_html = "index.html"

html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🌹Feliz Cumpleaños Querida Fernanda🌹</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      text-align: center;
      position: relative;
    }
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; right: 0; bottom: 0;
      background: url('https://i.makeagif.com/media/2-14-2021/MAfEOC.gif') center center fixed;
      background-size: cover;
      opacity: 0.35;
      z-index: -1;
    }
    .corner {
      position: fixed;
      width: 100px;
      height: 100px;
      z-index: 10;
    }
    .top-left { top: 10px; left: 10px; }
    .top-right { top: 10px; right: 10px; }
    .bottom-left { bottom: 10px; left: 10px; }
    .bottom-right { bottom: 10px; right: 10px; }

    .back-button {
      position: fixed;
      top: 15px;
      left: 110px;
      background-color: #ff6699;
      color: white;
      padding: 8px 14px;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      z-index: 9;
    }

    .back-button {
      position: fixed;
      top: 15px;
      left: 110px;
      background-color: #ff6699;
      color: white;
      padding: 8px 14px;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      z-index: 9;
    }
    h1 {
      margin-top: 80px;
      color: #cc3366;
      font-size: 2.5em;
      text-shadow: 1px 1px 2px #fff;
    }
    .envelope { width: 150px; margin-top: 25px; cursor: pointer; }
    .menu { display: none; margin-top: 30px; }
    .menu-item { display: inline-block; margin: 10px 30px; text-align: center; }
    .menu-item img { width: 120px; cursor: pointer; }
    .menu-item span { display: block; margin-top: 8px; font-weight: bold; color: #cc3366; }
    .section {
      display: none;
      position: relative;
      margin: 40px auto;
      padding: 20px;
      background: rgba(255,255,255,0.9);
      border-radius: 10px;
      max-width: 600px;
      color: #000;
      box-shadow: 0 0 10px rgba(0,0,0,0.1);
      z-index: 1;
    }
    .side-img {
      position: absolute;
      width: 160px;
      top: 50%;
      transform: translateY(-50%);
      z-index: 0;
    }
    .section#video .side-img.left,
    .section#carta .side-img.left,
    .section#acrostico .side-img.left { left: -180px; }
    .section#video .side-img.right,
    .section#carta .side-img.right,
    .section#acrostico .side-img.right { right: -180px; }
    @media (max-width: 600px) { .side-img { display: none; } }
    video { width: 100%; border-radius: 10px; }
  </style>
</head>
<body>
  <button class="back-button" onclick="goBack()">Regresar</button>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-right" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-right" /></a>
  
  <h1>🌹Querida Fernanda, Feliz Cumpleaños y Feliz Vida🌹</h1>
  <p><strong>❤Gracias por ser una mujer maravillosa que ilumina la vida de todos los que te conocemos. Sigue adelante luchando por tus sueños y nunca olvides que hay personas que te queremos y apoyamos siempre. Recuerda lo valiosa y talentosa que eres y que nunca estás sola, ahí estaré siempre que me lo permitas y me necesites❤</strong></p>
  <br />
  <p><strong>🌹Por favor da clic en la "ROSA" para empezar🌹</strong></p>
  <br />
  <img src="https://i.pinimg.com/originals/a0/5a/cf/a05acf4dc41f3d94dea2703003c29359.gif" class="envelope" onclick="document.getElementById('menu').style.display='block'" />
  
  <p>🌹Ninguna flor se compara con la belleza que tienes tanto en tu interior como en el exterior. Ser una buena persona es lo más importante, y tú lo eres: llena de valores y principios. Nadie se compara contigo, eres única en el mundo y eso te hace aún más valiosa. Te pido perdón y espero te guste este detalle🌹</p>
  
  <div id="menu" class="menu">
    <p><strong>Por favor da clic en cada imagen para abrir tu sorpresa 🎁</strong></p>
     <p>💌1. La primera es una carta que te pido leas detenidamente y me digas qué piensas 💌</p>
     <p>🎶2. Es el video de una canción que te dedico 🎶</p>
     <p>🌹3. Es una sorpresa, un poema corto de mi autoría que espero te guste 🌹</p>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/ca/7c/7a/ca7c7a089784e8f02ca4d81d9ae008ab.gif" onclick="show('carta')" />
      <span>Carta</span>
    </div>
    <div class="menu-item">
      <img src="https://media.tenor.com/QCIc7zrtCroAAAAM/ds-love-music-hearts.gif" onclick="show('video')" />
      <span>Video</span>
    </div>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" onclick="show('acrostico')" />
      <span>Sorpresa</span>
    </div>
  </div>

  <div id="carta" class="section">
    <img src="mi_imagen1.jpg" class="side-img left">
    <img src="https://media.tenor.com/JlLG6zqa1yYAAAAM/meper-donas.gif" class="side-img right">
    <h2>💌 Carta para Fernanda 💌</h2>
    <p>Mi querida Fernanda,<br /><br />
    Querida Fernanda,

Hoy celebro con alegría el día en que llegaste al mundo, porque tu existencia ilumina la vida de quienes tenemos la suerte de conocerte. Feliz cumpleaños, mi querida Fernanda. Que este nuevo año te regale salud, paz, y muchos momentos que te hagan sonreír.

Quiero desearte también que cada meta que te propongas se cumpla, que tus estudios y tus sueños se conviertan en realidades, y que nunca falten personas que te apoyen y te recuerden lo valiosa que eres. Que este cumpleaños sea el inicio de un año lleno de bendiciones y alegrías para ti.

Quiero aprovechar esta ocasión para abrirte mi corazón. Desde que compartimos esta exclusividad, he sentido que tengo algo muy valioso: tu confianza y tu presencia en mi vida. Amo esa exclusividad, porque me hace sentir que estamos construyendo algo único, y lo que más deseo es que podamos dar el siguiente paso, que seas mi novia, y que juntos sigamos escribiendo nuestra historia.

Te amo, Fernanda. Amo tu forma de ser, tu dedicación, tu ternura, y la fuerza con la que persigues tus sueños. No quiero perder lo que tenemos, porque para mí eres especial y quiero cuidarlo con todo mi corazón.

Gracias por existir, gracias por permitirme estar cerca de ti. Hoy te celebro, y también celebro la esperanza de que podamos caminar juntos, con sinceridad y cariño.

Con todo mi amor  
    <br /><br />Feliz cumpleaños, Melegim.  
    <br />Att: Anthony.R</p> 
  </div>

  <div id="video" class="section">
    <img src="mi_imagen2.jpg" class="side-img left">
    <img src="https://gifs.org.es/gifs/2022/10/feliz-cumple-tarta-animada.gif" class="side-img right">
    <h2>🎶Canción🎶</h2>
    <video controls>
      <source src="mi_video.mp4" type="video/mp4" />
      Tu navegador no admite la reproducción de video.
    </video>
    <p>🎶🌹Fernanda, esta canción te la dedico porque desde que te conocí sentí que eres una mujer maravillosa por quien vale la pena esperar. Me cautivaste con tu forma de ser, tu belleza y tu autenticidad. Aunque sé que no todo ha sido fácil y tal vez te molesté en mi intento de demostrarte mi amor, esta canción expresa lo que muchas veces no supe decirte en mensajes o en la llamada.  
    Si el ritmo no es de tu agrado, solo te pido que escuches la letra con atención, porque ahí está el mensaje que quiero transmitirte. Gracias por existir.🌹🎶</p>
  </div>

    <div id="acrostico" class="section">
    <img src="mi_imagen3.jpg" class="side-img left">
    <img src="https://i.pinimg.com/originals/7f/3c/bb/7f3cbb89a91d158168ab89594825e375.gif" class="side-img right">
    <h2> Acróstico - 🌹 Fernanda 🌹</h2>
    <p style="text-align: left;">
      <strong>💌F</strong> - uerza y ternura se encuentran en tu mirada,<br />
      <strong>💌E</strong> - res inspiración que nunca se apaga,<br />
      <strong>💌R</strong> - azones infinitas tengo para admirarte,<br />
      <strong>💌N</strong> - unca dejo de pensarte y soñarte,<br />
      <strong>💌A</strong> - legras mi vida con tu presencia,<br />
      <strong>💌N</strong> - ada se compara con tu esencia,<br />
      <strong>💌D</strong> - ías contigo serían un regalo,<br />
      <strong>💌A</strong> - gradezco al destino por haberte encontrado. 💌
    </p>
    <p>🌹Te deseo lo mejor en este nuevo año de vida, que esté lleno de bendiciones y éxitos. Te quiero mucho y espero que te haya gustado este detalle🌹</p>
  </div>

  <script>
    function show(id) {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById(id).style.display = 'block';
    }
    function goBack() {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById('menu').style.display = 'none';
    }
  </script>
</body>
</html>
"""

with open(archivo_html, "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("file://" + os.path.abspath(archivo_html))

print("✅ Página completamente actualizada con carta, video, acróstico y estilo refinado para Fernanda.")
