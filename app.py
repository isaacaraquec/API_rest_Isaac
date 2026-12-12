from flask import Flask, jsonify

app = Flask(__name__)

coches = [
    {
        "marca":"BMW",
        "modelo":"M2",
        "color":"negro",
        "motor":"L6",
        "anio":2025,
        "potencia_cv":480,
        "aceleracion_0_100":4.0,
        "velocidad_max":250,
        "precio_eur":98500,
        "imagen":"https://prod.cosy.bmw.cloud/bmwweb/cosySec?COSY-EU-100-73315jAvmZ7dgMrFRRUQ8J2jD5lk1tcDVXOyzoVBDFMVtjCekxaQBfXRTlKOXtQmSxZlkIVhZ7dXABN7T7c1QrO2krlROWUmgXAeHCrmMTVkHNekxFw0dXRT2c0%25b4hFUymEEagdI64XM6yvLB9lrE76SiKKM4eJOiwWNRbsj43aJDW2aKqfv9jjmqjycIfDyLOEO2TqTJIsI1OL3uBrBM1JdSeZsdYuzVMRrxdSkNh5ZzTVA0ogRkZNF4Hv5xR0Kc%252g8a4WxfjTpUcP81D3VGxbUEqdr889GsLzZBUiprJ8yrGw6ZuUcWptYRSGxw67m5Vp7bYCygN6C8mlTv0YlHyX324m8ZTQdjcybj3azDxT%25odnkq83flzOALUd7SkIFJGzSJABKupkVuFeWS6A9dKMPVYFXKWhbNmUhIPo90yGCBbHi4Tplo9%25wc36k7iftxdYrxw178zmZptECUkyRe7slGATwJCrXpF3tplZQ6Kd7FXRaYWB9EQ5nmPeHRagOybMDCnvIT9hqcO2B3ioL8IjedwHG5BDMzt%25p6eqhk7f%25FMLoAC1cGhJHFlE5xou%25KXs17HSfWQxDD%25V1Pa8TffNEbnUxr10s9OGwoE4riIreYscZqZXsjoKNHOkvoubf4Bw8jK5AfwKVHWJdoS7GqYuzHuxXgEsUrOUwkRLGwgRHErZbF9cvGL38kIVpZ7dAMsnvz4UCStUDCVS2"
    },
    {
        "marca":"Ferrari",
        "modelo":"LaFerrari",
        "color":"rojo",
        "motor":"V12",
        "anio":2013,
        "potencia_cv":963,
        "aceleracion_0_100":3.0,
        "velocidad_max":350,
        "precio_eur":1300000,
        "imagen":"https://png.pngtree.com/png-vector/20240715/ourmid/pngtree-sleek-and-powerful-ferrari-laferrari-png-image_12997786.png"
    },
    {
        "marca":"Ford",
        "modelo":"Mustang GT",
        "color":"azul",
        "motor":"V8",
        "anio":2025,
        "potencia_cv":446,
        "aceleracion_0_100":5.3,
        "velocidad_max":250,
        "precio_eur":61150,
        "imagen":"https://cdn-datak.motork.net/configurator-icon/cars/es/800/FORD/MUSTANG/44523_COUPE-2-DOORS/ford-mustang-fastback-side-view.png"
    }
]


@app.route('/coches', methods=['GET'])
def obtener_coches():
    return jsonify(coches)


@app.route('/coches/ver', methods=['GET'])
def ver_coches():
    html = ""
    for coche in coches:
        html += f"{coche['marca']} {coche['modelo']} | Color: {coche['color']} | Motor: {coche['motor']}<br><br>"
        html += f"<img src='{coche['imagen']}' width='500'><br>"
    return html


if __name__ == '__main__':
    app.run(debug=True, port=5000)