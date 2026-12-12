from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/coches', methods=['GET'])
def obtener_coches():
    
    coches = [
        {
            "marca":"BMW",
            "modelo":"M2",
            "color":"negro",
            "motor":"V6", 
            "imagen":"https://prod.cosy.bmw.cloud/bmwweb/cosySec?COSY-EU-100-73315jAvmZ7dgMrFRRUQ8J2jD5lk1tcDVXOyzoVBDFMVtjCekxaQBfXRTlKOXtQmSxZlkIVhZ7dXABN7T7c1QrO2krlROWUmgXAeHCrmMTVkHNekxFw0dXRT2c0%25b4hFUymEEagdI64XM6yvLB9lrE76SiKKM4eJOiwWNRbsj43aJDW2aKqfv9jjmqjycIfDyLOEO2TqTJIsI1OL3uBrBM1JdSeZsdYuzVMRrxdSkNh5ZzTVA0ogRkZNF4Hv5xR0Kc%252g8a4WxfjTpUcP81D3VGxbUEqdr889GsLzZBUiprJ8yrGw6ZuUcWptYRSGxw67m5Vp7bYCygN6C8mlTv0YlHyX324m8ZTQdjcybj3azDxT%25odnkq83flzOALUd7SkIFJGzSJABKupkVuFeWS6A9dKMPVYFXKWhbNmUhIPo90yGCBbHi4Tplo9%25wc36k7iftxdYrxw178zmZptECUkyRe7slGATwJCrXpF3tplZQ6Kd7FXRaYWB9EQ5nmPeHRagOybMDCnvIT9hqcO2B3ioL8IjedwHG5BDMzt%25p6eqhk7f%25FMLoAC1cGhJHFlE5xou%25KXs17HSfWQxDD%25V1Pa8TffNEbnUxr10s9OGwoE4riIreYscZqZXsjoKNHOkvoubf4Bw8jK5AfwKVHWJdoS7GqYuzHuxXgEsUrOUwkRLGwgRHErZbF9cvGL38kIVpZ7dAMsnvz4UCStUDCVS2"
        },
        {
            "marca":"Ferrari",
            "modelo":"La Ferrari",
            "color":"rojo",
            "motor":"V12",
            "imagen":"https://us.123rf.com/450wm/flyingdoctor1/flyingdoctor12208/flyingdoctor1220800051/189804894-ilustraci%C3%B3n-de-un-ferrari-458-aislado-alta-calidad.jpg?ver=6"
        },   
        {
            "marca":"Ford",
            "modelo":"Mustang",
            "color":"azul",
            "motor":"V8", 
            "imagen":"https://cdn-datak.motork.net/configurator-icon/cars/es/800/FORD/MUSTANG/44523_COUPE-2-DOORS/ford-mustang-fastback-side-view.png"
        }     
    ]

    html = ""
    for coche in coches:
        html += f"{coche['marca']} {coche['modelo']} | Color: {coche['color']} | Motor: {coche['motor']}<br><br>"
        html += f"<img src='{coche['imagen']}' width='500'><br>"
    return html


if __name__ == '__main__':
    app.run(debug=True, port=5000)