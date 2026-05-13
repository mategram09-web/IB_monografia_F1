import csv
import matplotlib.pyplot as plt

# 1. CONSTANTES DEL MODELO (F1 2024 - Calibradas)
MASA = 798.0           
G = 9.81               
RHO = 1.225            
AREA_ALA = 0.67       
MU = 1.7               
FUERZA_MOTOR = 6546.97 
V_META_KMH = 300.0
V_META_MS = V_META_KMH / 3.6 
DT = 0.005               

# Aerodinámica Base F1
CD_BASE = 1.56
CL_BASE = 2.50

# 2. DATOS DE ABBOTT (NACA 4412)
datos_perfil = {
    0: (0.41, 0.0070), 2: (0.62, 0.0075), 4: (0.83, 0.0082),
    6: (1.04, 0.0095), 8: (1.25, 0.0115), 10: (1.42, 0.0145),
    12: (1.55, 0.0190), 14: (1.63, 0.0260), 16: (1.67, 0.0380),
    18: (1.45, 0.0900), 20: (1.20, 0.1500)
}

resultados_graficos = []
resumen_tabla = []

# 3. EJECUCIÓN CON INTEGRACIÓN DE EULER
for angulo, (cl_p, cd_p) in datos_perfil.items():
    v, x, t = 0.1, 0.0, 0.0
    h_v, h_t, h_a = [], [], []
    
    cl_total = CL_BASE + cl_p
    cd_total = CD_BASE + cd_p
    
    while v < V_META_MS:
        downforce = 0.5 * RHO * (v**2) * AREA_ALA * cl_total
        drag = 0.5 * RHO * (v**2) * AREA_ALA * cd_total
        
        f_normal = (MASA * G) + downforce
        traccion_max = f_normal * MU
        f_propulsora = min(FUERZA_MOTOR, traccion_max)
        f_neta = f_propulsora - drag
        
        if f_neta <= 0:
            h_a.append(0)
            break
            
        a = f_neta / MASA
        x += v * DT       
        v += a * DT       
        t += DT           
        
        h_v.append(v * 3.6)
        h_t.append(t)
        h_a.append(a)
        
        if t > 35: break 

    resultados_graficos.append({
        'ang': angulo, 't': h_t, 'v': h_v, 'a': h_a,
        't_fin': t, 'x_fin': x, 'v_fin': v * 3.6, 'a_fin': h_a[-1] if h_a else 0
    })
    resumen_tabla.append((angulo, t, x, v * 3.6))

# FIGURA 1: VELOCIDAD 
plt.figure(1, figsize=(14, 7))
for res in resultados_graficos:
    etiqueta = f"Ang {res['ang']:>2}° | T: {res['t_fin']:>5.2f}s | Dist: {res['x_fin']:>6.1f}m | V: {res['v_fin']:.1f} km/h"
    plt.plot(res['t'], res['v'], label=etiqueta)

plt.title('Velocidad vs Tiempo: Análisis de Meta (300.0 km/h)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Velocidad (km/h)')
plt.axhline(y=V_META_KMH, color='r', linestyle='--', alpha=0.3)
plt.grid(True, alpha=0.2)
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), fontsize='small', title="Resultados al corte")
plt.tight_layout() 

# FIGURA 2: ACELERACIÓN 
plt.figure(2, figsize=(14, 7))
for res in resultados_graficos:
    etiqueta = f"Ang {res['ang']:>2}° | T: {res['t_fin']:>5.2f}s | Dist: {res['x_fin']:>6.1f}m | A: {res['a_fin']:>4.2f} m/s²"
    plt.plot(res['t'], res['a'], label=etiqueta)

plt.title('Aceleración Instantánea vs Tiempo')
plt.xlabel('Tiempo (s)')
plt.ylabel('Aceleración (m/s²)')
plt.grid(True, alpha=0.2)
# Leyenda afuera arriba a la derecha
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), fontsize='small', title="Resultados al corte")
plt.tight_layout() # Ajusta los márgenes

plt.show()

# 4. TABLA DE CONSOLA
print(f"{'Ángulo':<8} | {'Tiempo (s)':<12} | {'Distancia (m)':<15} | {'V final':<10}")
print("-" * 60)
for ang, tiempo, dist, v_final in resumen_tabla:
    print(f"{ang:<8} | {tiempo:<12.3f} | {dist:<15.3f} | {v_final:.2f}")