# seed_data.py
from app import create_app
from app.extensions import db
from app.models.models import Usuario
from app.models.persona import Persona
from app.models.linea import Linea
from app.models.ruta import Ruta
from app.models.parada import Parada
from app.models.ruta_parada import RutaParada
from app.models.bus import Bus
from app.models.esp32 import Esp32
from app.models.deteccion import Deteccion
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    print("=" * 60)
    print("SEED COMPLETO")
    print("=" * 60)

    # 1 admin
    admin = Usuario.query.filter_by(email="admin@ejemplo.com").first()
    if not admin:
        admin = Usuario(
            nombre="Admin Sistema",
            email="admin@ejemplo.com",
            password=generate_password_hash("Admin123!"),
            isAdmin=True,
            rol="admin",
        )
        db.session.add(admin)
        db.session.commit()
        print("[OK] Admin: admin@ejemplo.com / Admin123!")
    else:
        print("[OK] Admin existente")

    # 2 personas
    personas_data = [
        ("Carlos", "Perez", "V-10000001", "presidente"),
        ("Maria", "Gonzalez", "V-10000002", "presidente"),
        ("Jose", "Rodriguez", "V-10000003", "presidente"),
        ("Ana", "Martinez", "V-10000004", "presidente"),
        ("Luis", "Fernandez", "V-10000005", "presidente"),
        ("Pedro", "Ramirez", "V-20000001", "secretario"),
        ("Laura", "Torres", "V-20000002", "secretario"),
        ("Diego", "Sanchez", "V-20000003", "secretario"),
        ("Sofia", "Diaz", "V-20000004", "secretario"),
        ("Andres", "Vargas", "V-20000005", "secretario"),
    ]

    personas = []
    for nombre, apellido, cedula, rol in personas_data:
        p = Persona.query.filter_by(cedula=cedula).first()
        if not p:
            p = Persona(
                nombre=nombre,
                apellido=apellido,
                cedula=cedula,
                correo=f"{nombre.lower()}.{apellido.lower()}@ejemplo.com",
                telefono="0414-0000000",
                rol=rol,
            )
            db.session.add(p)
        personas.append(p)
    db.session.commit()
    print(f"[OK] Personas: {len(personas)}")

    presidentes = personas[:5]
    secretarios_persona = personas[5:]

    # 3 usuarios secretarios
    usuarios_secretarios = []
    for p in secretarios_persona:
        u = Usuario.query.filter_by(email=p.correo).first()
        if not u:
            u = Usuario(
                nombre=f"{p.nombre} {p.apellido}",
                email=p.correo,
                password=generate_password_hash("Secretario123!"),
                isAdmin=False,
                rol="secretario",
                persona_id=p.id,
            )
            db.session.add(u)
        usuarios_secretarios.append(u)
    db.session.commit()
    print(f"[OK] Secretarios: {len(usuarios_secretarios)}")

    # 4 lineas
    lineas_data = [
        ("Linea 15", "J-11111111-1", "#74A9D3"),
        ("Linea 12", "J-22222222-2", "#E63946"),
        ("Linea 8",  "J-33333333-3", "#2A9D8F"),
        ("Linea 3",  "J-44444444-4", "#F4A261"),
        ("Linea 7",  "J-55555555-5", "#8E44AD"),
    ]

    lineas = []
    for i, (nombre, rif, color) in enumerate(lineas_data):
        l = Linea.query.filter_by(nombre=nombre).first()
        if not l:
            l = Linea(
                nombre=nombre,
                rif=rif,
                color=color,
                presidente_id=presidentes[i].id,
                secretario_id=usuarios_secretarios[i].id,
            )
            db.session.add(l)
        lineas.append(l)
    db.session.commit()
    print(f"[OK] Lineas: {len(lineas)}")

    # 5 paradas
    paradas_data = [
        ("Terminal Los Teques", "10.350266,-67.041990"),
        ("Plaza Bolivar", "10.347427,-67.042286"),
        ("Calle 10", "10.347319,-67.041455"),
        ("Mercado Municipal", "10.350117,-67.041171"),
        ("Hospital Central", "10.344463,-67.041852"),
        ("Estadio Los Teques", "10.340886,-67.040997"),
        ("Universidad Politecnica", "10.335736,-67.041802"),
        ("Centro Comercial", "10.329005,-67.042200"),
        ("Parque Los Coquitos", "10.352000,-67.045000"),
        ("Redoma El Tambor", "10.345000,-67.038000"),
        ("Cecilio Acosta", "10.342000,-67.043500"),
        ("Los Lagos", "10.338000,-67.039000"),
        ("El Paso", "10.336000,-67.044000"),
        ("La Matica", "10.332000,-67.040000"),
        ("Carrizal", "10.348000,-67.047000"),
        ("San Pedro", "10.343000,-67.046000"),
        ("Brisas del Jarillo", "10.337000,-67.048000"),
        ("Altos de Guaicaipuro", "10.330000,-67.046000"),
    ]

    paradas = []
    for nombre, coords in paradas_data:
        p = Parada.query.filter_by(nombre=nombre).first()
        if not p:
            p = Parada(nombre=nombre, coordenadas=coords, status="activa")
            db.session.add(p)
        paradas.append(p)
    db.session.commit()
    print(f"[OK] Paradas: {len(paradas)}")

    # 6 rutas con paradas y tiempos
    rutas_data = [
        # linea 15
        ("Ruta Norte-Sur", 0, [0, 1, 2, 3, 4], [5, 10, 15, 5]),
        ("Ruta Centro", 0, [0, 2, 5, 9, 12], [8, 12, 7, 6]),
        ("Ruta Circunvalacion", 0, [4, 6, 8, 10, 3], [6, 9, 11, 5]),
        # linea 12
        ("Ruta Este-Oeste", 1, [3, 4, 5, 6, 7], [7, 9, 10, 8]),
        ("Ruta Universidad", 1, [1, 6, 8, 11], [10, 8, 12]),
        # linea 8
        ("Ruta Los Lagos", 2, [0, 9, 12, 13, 14], [8, 11, 9, 7]),
        ("Ruta El Tambor", 2, [2, 9, 11, 15], [9, 10, 8]),
        # linea 3
        ("Ruta San Pedro", 3, [0, 15, 16, 17], [10, 12, 9]),
        ("Ruta Carrizal", 3, [1, 14, 15, 16], [9, 11, 10]),
        # linea 7
        ("Ruta Altos", 4, [4, 10, 13, 17], [11, 10, 12]),
        ("Ruta Brisas", 4, [3, 8, 11, 16], [8, 9, 10]),
    ]

    rutas = []
    for nombre, idx_linea, idx_paradas, tiempos in rutas_data:
        r = Ruta.query.filter_by(nombre=nombre).first()
        if not r:
            r = Ruta(
                nombre=nombre,
                id_linea=lineas[idx_linea].id,
                status="activa",
            )
            db.session.add(r)
            db.session.commit()

            for orden, (idx_p, tiempo) in enumerate(zip(idx_paradas, tiempos), start=1):
                rp = RutaParada(
                    id_ruta=r.id,
                    id_parada=paradas[idx_p].id,
                    orden_parada=orden,
                    tiempo_estimado_min=tiempo,
                )
                db.session.add(rp)
            db.session.commit()
        rutas.append(r)
    print(f"[OK] Rutas: {len(rutas)}")

    # 7 buses - 2 por ruta, uno para ida y otro para vuelta
    buses_data = [
        # linea 15
        ("ABC123", "Linea 15", "Ruta Norte-Sur"),
        ("DEF456", "Linea 15", "Ruta Norte-Sur"),
        ("GHI789", "Linea 15", "Ruta Centro"),
        ("JKL012", "Linea 15", "Ruta Centro"),
        ("MNO345", "Linea 15", "Ruta Circunvalacion"),
        ("PQR678", "Linea 15", "Ruta Circunvalacion"),
        # linea 12
        ("STU901", "Linea 12", "Ruta Este-Oeste"),
        ("VWX234", "Linea 12", "Ruta Este-Oeste"),
        ("YZA567", "Linea 12", "Ruta Universidad"),
        ("BCD890", "Linea 12", "Ruta Universidad"),
        # linea 8
        ("EFG123", "Linea 8", "Ruta Los Lagos"),
        ("HIJ456", "Linea 8", "Ruta Los Lagos"),
        ("KLM789", "Linea 8", "Ruta El Tambor"),
        ("NOP012", "Linea 8", "Ruta El Tambor"),
        # linea 3
        ("QRS345", "Linea 3", "Ruta San Pedro"),
        ("TUV678", "Linea 3", "Ruta San Pedro"),
        ("WXY901", "Linea 3", "Ruta Carrizal"),
        ("ZAB234", "Linea 3", "Ruta Carrizal"),
        # linea 7
        ("CDE567", "Linea 7", "Ruta Altos"),
        ("FGH890", "Linea 7", "Ruta Altos"),
        ("IJK123", "Linea 7", "Ruta Brisas"),
        ("LMN456", "Linea 7", "Ruta Brisas"),
    ]

    buses = []
    for placa, nombre_linea, nombre_ruta in buses_data:
        b = Bus.query.filter_by(placa=placa).first()
        linea = Linea.query.filter_by(nombre=nombre_linea).first()
        ruta = Ruta.query.filter_by(nombre=nombre_ruta).first()
        if not linea or not ruta:
            print(f"[SKIP] No se encontro linea o ruta para {placa}")
            continue
        if not b:
            b = Bus(
                placa=placa,
                id_linea=linea.id,
                id_ruta=ruta.id,
                id_secretario=linea.secretario_id,
                status="activa",
            )
            db.session.add(b)
        else:
            b.id_linea = linea.id
            b.id_ruta = ruta.id
            b.status = "activa"
        buses.append(b)
    db.session.commit()
    print(f"[OK] Buses: {len(buses)}")

    # 8 esp32
    for i, b in enumerate(buses[:8]):
        mac = f"AA:BB:CC:00:00:{i:02d}"
        e = Esp32.query.filter_by(mac=mac).first()
        if not e:
            db.session.add(
                Esp32(
                    mac=mac,
                    tipo_dispositivo="bus",
                    pass_hash=generate_password_hash("esp32pass"),
                    id_vehiculo=b.id_vehiculo,
                    version_firmware="1.0.0",
                    status="activo",
                )
            )
    for i, p in enumerate(paradas[:8]):
        mac = f"DD:EE:FF:00:00:{i:02d}"
        e = Esp32.query.filter_by(mac=mac).first()
        if not e:
            db.session.add(
                Esp32(
                    mac=mac,
                    tipo_dispositivo="parada",
                    pass_hash=generate_password_hash("esp32pass"),
                    id_parada=p.id,
                    version_firmware="1.0.0",
                    status="activo",
                )
            )
    db.session.commit()
    print("[OK] ESP32")

    # 9 detecciones - 2 buses por ruta, uno en cada direccion
    ahora = datetime.now()
    total_det = 0

    # para cada ruta, el primer bus va de ida (parada temprana)
    # y el segundo va de vuelta (parada tardia)
    # se guarda por placa el offset de paradas recorridas
    offset_por_placa = {}

    # agrupar buses por ruta
    buses_por_ruta = {}
    for bus in buses:
        buses_por_ruta.setdefault(bus.id_ruta, []).append(bus)

    for id_ruta, buses_ruta in buses_por_ruta.items():
        ruta_paradas = (
            RutaParada.query.filter_by(id_ruta=id_ruta)
            .order_by(RutaParada.orden_parada)
            .all()
        )
        if len(ruta_paradas) < 2:
            continue

        total_paradas = len(ruta_paradas)

        for i, bus in enumerate(buses_ruta):
            if i == 0:
                # bus de ida: recorre desde la primera parada hacia adelante
                # detecciones en las primeras 2 paradas
                paradas_bus = ruta_paradas[:2]
                minutos_atras = 0
            else:
                # bus de vuelta: viene desde la ultima parada hacia atras
                # detecciones en las ultimas 2 paradas
                paradas_bus = list(reversed(ruta_paradas[-2:]))
                minutos_atras = 0

            for rp in paradas_bus:
                fecha = ahora - timedelta(minutes=minutos_atras)

                existe = Deteccion.query.filter(
                    Deteccion.id_vehiculo == bus.id_vehiculo,
                    Deteccion.id_parada == rp.id_parada,
                    Deteccion.fecha_hora >= ahora - timedelta(minutes=10),
                ).first()

                if not existe:
                    db.session.add(
                        Deteccion(
                            id_vehiculo=bus.id_vehiculo,
                            id_parada=rp.id_parada,
                            fecha_hora=fecha,
                        )
                    )
                    total_det += 1

                minutos_atras += rp.tiempo_estimado_min or 5

    db.session.commit()
    print(f"[OK] Detecciones insertadas: {total_det}")

    print()
    print("=" * 60)
    print("SEED COMPLETADO")
    print("=" * 60)
    print("Admin: admin@ejemplo.com / Admin123!")
    print("Secretario: pedro.ramirez@ejemplo.com / Secretario123!")
    print()
    print("Lineas:", ", ".join(f"{l.id}:{l.nombre}" for l in lineas))
    print("Rutas:", ", ".join(f"{r.id}:{r.nombre}" for r in rutas))
    print("Buses:", ", ".join(f"{b.id_vehiculo}:{b.placa}" for b in buses))
    print()
    print("Paradas compartidas para probar varios buses:")
    print("  23 Terminal Los Teques  -> rutas 12, 13, 14")
    print("  26 Mercado Municipal    -> rutas 12, 15, 14")
    print("  27 Hospital Central     -> rutas 12, 15")
    print("  34 Los Lagos            -> rutas 16, 17")
    print("  35 El Paso              -> rutas 16, 13")
    print()
    print("Prueba:")
    print("  http://192.168.1.106:5001/admin/eta?id_ruta=12&id_parada=26")
    print("  http://192.168.1.106:5001/admin/eta?id_ruta=15&id_parada=26")
    print("  http://192.168.1.106:5001/admin/eta?id_ruta=14&id_parada=26")
    print("=" * 60)