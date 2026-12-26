"""Cuenta las palabras que se dicen en cada bloque de guion/curso.md y las pasa a minutos.
   python3 guion/cuenta.py [palabras por minuto, por defecto 150]"""
import os, re, sys
PPM = float(sys.argv[1]) if len(sys.argv) > 1 else 140
ESPERA = 4      # segundos sin voz por plano, de media: la app trabajando, un clic, un cambio de pantalla
AQUI = os.path.dirname(os.path.abspath(__file__))
OBJ = {'N1': 5.25, 'N2': 5.0, 'N3': 4.75, 'N4': 3.75, 'N5': 4.25, 'N6': 2.25, 'F': 2.75, 'C': 0.5}
NOM = {'N1': 'Nivel 1', 'N2': 'Nivel 2', 'N3': 'Nivel 3', 'N4': 'Nivel 4', 'N5': 'Nivel 5', 'N6': 'Nivel 6', 'F': 'Proyecto final', 'C': 'Cierre'}
dicho, tecleado, planos = {}, {}, {}
for l in open(os.path.join(AQUI, 'curso.md'), encoding='utf-8'):
    m = re.match(r'\| (N\d|F|C)-(\d+) \| (.*?) \| (.*) \|\s*$', l)
    if not m: continue
    b = m[1]; dicho[b] = dicho.get(b, 0) + len(m[3].split()); planos[b] = planos.get(b, 0) + 1
    tecleado[b] = tecleado.get(b, 0) + sum(len(x.split()) for x in re.findall(r'\*\*Escribe:\*\* «(.*?)»', m[4]))
mm = lambda x: f'{round(x * 60) // 60}:{round(x * 60) % 60:02d}'
print(f'{"Bloque":15} {"planos":>6} {"dice":>5} {"teclea":>6} {"dura":>6} {"objetivo":>8}')
tv = to = 0
for b in OBJ:
    v = (dicho.get(b, 0) + tecleado.get(b, 0)) / PPM + planos.get(b, 0) * ESPERA / 60; tv += v; to += OBJ[b]
    print(f'{NOM[b]:15} {planos.get(b, 0):>6} {dicho.get(b, 0):>5} {tecleado.get(b, 0):>6} {mm(v):>6} {mm(OBJ[b]):>8}')
print(f'{"Total":15} {sum(planos.values()):>6} {sum(dicho.values()):>5} {sum(tecleado.values()):>6} {mm(tv):>6} {mm(to):>8}')
print(f'\nA {PPM:.0f} palabras por minuto, leyendo también los encargos, más {ESPERA} s sin voz por plano.')
print(f'Con el tráiler (2:00): {mm(tv + 2)} en total, para un objetivo de {mm(to + 2)}.')
