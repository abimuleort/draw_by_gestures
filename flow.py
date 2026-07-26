'''
27/06/2026 22:41
Flujo del proyecto:
A partir del proyecto base "hand motion detector" escalar y agregar funciones para dibujar
segun los gestos que se realizan con las manos, las funciones seran las siguientes:
dedo indice arriba: dibujar
dos dedos arriba: mover
cinco dedos arriba: borrar
meñique arriba: cambiar color 
El proyecto se dividen en varios archivos, ademas de la base que habia preparado "script.py"
que son los siguientes:
gesture_detector: recibira los landmarks de mediapipe y devuelve el nombre del gesto actual (gestos guardados en variables)
aqui se comparan los tips y MCPs
canvas: no discrimina camara ni manos, su unico trabajo consiste en recibir comandos y mantener internamente una imagen numpy
sobre la que va a dibujar con cv2 
script(mi archivo actual): lee la camara, llama a mediapipe, pasa los landmarks a gesture_detector, segun lo que devuelva llama al metodo que
le corresponde de canvas, al final se combinan lienzo y frame de la camara y se muestra 
'''