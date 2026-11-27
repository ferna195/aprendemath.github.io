from flask import Flask, render_template, request

#inicializamos la aplicacion de flask
app = Flask(__name__)

#ruta 1:muestra la pagina principal con el formulario 
@app.route('/')
def index():
    return render_template('index.html')

#ruta 2: recibe los datos del formulario mediante el metodo POST
@app.route('/procesar', methods=['POST'])
def procesar():
    
    #capturamos los datos enviados desde los inputs del formulario html 
    nombre_estudiante = request.form.get('nombre')
    asignatura = request.form.get('asignatura')
    horas_estudio = request.form.get('horas') 
    ape = request.form.get('apellido') 
    comenta = request.form.get('comenta')
    
    #enviamos los datos capturados hacia la plantilla de resultados 
    return render_template ('resultado.html',
                            nombre=nombre_estudiante,
                            asig=asignatura,
                            horas=horas_estudio, 
                            ape= ape,  
                            comenta= comenta



                            )
    
if __name__=='__main__':
        #ejecutamos el servidor en modo de desarollo local 
        app.run(debug=True)  
