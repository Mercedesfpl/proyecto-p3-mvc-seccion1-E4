# debug_eta.py
from app import create_app
from app.extensions import db
from app.models import Deteccion, Bus, RutaParada
from app.services.etaService import calcular_etas
from sqlalchemy import func

app = create_app()

with app.app_context():
    print("=" * 60)
    print("DIAGNOSTICO ETA")
    print("=" * 60)

    print("\n1. Total detecciones:", Deteccion.query.count())

    print("\n2. Detecciones por bus:")
    rows = (
        db.session.query(Deteccion.id_vehiculo, func.count(Deteccion.id_deteccion))
        .group_by(Deteccion.id_vehiculo)
        .all()
    )
    for id_vehiculo, count in rows:
        bus = Bus.query.get(id_vehiculo)
        print(
            f"   Bus {id_vehiculo} ({bus.placa if bus else '?'}) "
            f"ruta {bus.id_ruta if bus else '?'}: {count} detecciones"
        )

    print("\n3. Buses activos por ruta:")
    for id_ruta in [12, 13, 14, 15, 16, 17]:
        buses = Bus.query.filter_by(id_ruta=id_ruta, status="activa").all()
        print(f"   Ruta {id_ruta}: {len(buses)} -> {[b.placa for b in buses]}")

    print("\n4. Paradas de ruta 12 y 15:")
    for id_ruta in [12, 15]:
        rps = (
            RutaParada.query.filter_by(id_ruta=id_ruta)
            .order_by(RutaParada.orden_parada)
            .all()
        )
        print(
            f"   Ruta {id_ruta}:",
            [(rp.id_parada, rp.orden_parada) for rp in rps],
        )

    print("\n5. Resultado calcular_etas(12, 26):")
    result = calcular_etas(12, 26)
    print("   proximos_buses:", len(result.get("proximos_buses", [])))
    for b in result.get("proximos_buses", []):
        print("   ", b)

    print("\n6. Resultado calcular_etas(15, 26):")
    result = calcular_etas(15, 26)
    print("   proximos_buses:", len(result.get("proximos_buses", [])))
    for b in result.get("proximos_buses", []):
        print("   ", b)

    print("\n7. Resultado calcular_etas(14, 26):")
    result = calcular_etas(14, 26)
    print("   proximos_buses:", len(result.get("proximos_buses", [])))
    for b in result.get("proximos_buses", []):
        print("   ", b)

    print("=" * 60)
    