import csv
import matplotlib.pyplot as plt

# 1. CONSTANTES DEL MODELO (F1 2024)
MASA = 798.0           
G = 9.81               
RHO = 1.225            
AREA_ALA = 0.67       
MU = 1.7               
FUERZA_MOTOR = 6546.97 # Ajustada para alcanzar 350 km/h con carga aerodinámica
V_META_KMH = 356.4
V_META_MS = V_META_KMH / 3.6 
DT =  0.005               

# Aerodinámica Base F1 (Cuerpo y fondo plano)
CD_BASE = 1.56
CL_BASE = 2.50
# 2. DATOS DE ABBOTT (NACA 4412)
datos_perfil = {
    0: (0.41, 0.0070), 2: (0.62, 0.0075), 4: (0.83, 0.0082),
    6: (1.04, 0.0095), 8: (1.25, 0.0115), 10: (1.42, 0.0145),
    12: (1.55, 0.0190), 14: (1.63, 0.0260), 16: (1.67, 0.0380),
    18: (1.45, 0.0900), 20: (1.20, 0.1500)
}

plt.figure(figsize=(14, 8))
resumen_resultados = []

# 3. EJECUCIÓN CON INTEGRACIÓN DE EULER (x, v, t)
for angulo, (cl_p, cd_p) in datos_perfil.items():
    v = 0.1     # m/s
    x = 0.0     # m (Posición inicial)
    t = 0.0     # s
    
    historial_v = []
    historial_t = []
    
    cl_total = CL_BASE + cl_p
    cd_total = CD_BASE + cd_p
    
    # El bucle corre hasta alcanzar la velocidad meta
    while v < V_META_MS:
        downforce = 0.5 * RHO * (v**2) * AREA_ALA * cl_total
        drag = 0.5 * RHO * (v**2) * AREA_ALA * cd_total
        
        f_normal = (MASA * G) + downforce
        traccion_max = f_normal * MU
        f_propulsora = min(FUERZA_MOTOR, traccion_max)
        f_neta = f_propulsora - drag
        
        # Si el drag es mayor al motor, nunca llegará a 350 km/h
        if f_neta <= 0:
            break
            
        a = f_neta / MASA
        
        # INTEGRACIÓN DE EULER
        x += v * DT       # Nueva posición: x = x + v * dt
        v += a * DT       # Nueva velocidad: v = v + a * dt
        t += DT           # Actualización de tiempo
        
        historial_v.append(v * 3.6)
        historial_t.append(t)
        
        if t > 50: break # Seguridad

    # Solo guardamos si alcanzó la meta o se estabilizó
    resumen_resultados.append((angulo, t, x, v * 3.6))
    
    # Graficamos la curva de cada ángulo
    plt.plot(historial_t, historial_v, label=f'Ang: {angulo}° | T: {t:.3f}s | Dist: {x:.2f}m')

# 4. IMPRESIÓN DE RESULTADOS (3 cifras decimales para tiempo y distancia)
print(f"{'Ángulo':<8} | {'Tiempo (s)':<12} | {'Distancia (m)':<15} | {'V final':<10}")
print("-" * 55)
for ang, tiempo, dist, v_final in resumen_resultados:
    print(f"{ang:<8} | {tiempo:<12.3f} | {dist:<15.3f} | {v_final:.2f}")

# 5. CONFIGURACIÓN DEL GRÁFICO
plt.title(f'Simulación F1 2024: Tiempo y Distancia para alcanzar {V_META_KMH} km/h')
plt.xlabel('Tiempo (s)')
plt.ylabel('Velocidad (km/h)')
plt.axhline(y=V_META_KMH, color='r', linestyle='--', alpha=0.5)
plt.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize='small') 
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()