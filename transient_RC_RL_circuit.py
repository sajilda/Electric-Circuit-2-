import numpy as np 
import matplotlib.pyplot as plt 
# Calculate the transient response of the  R_L and R_C circuits

# Parameters
R = 1.0 # Resistance in ohms 
L = 0.5 # Inductance in henry 
C = 0.1 # Capacitance in farad 
V0 = 10.0 # Initial voltage   




# Time constants for the R_L and R_C circuits 
tau_L = L / R # Time constant for R_L circuit
tau_C = R * C # Time constant for R_C circuit



# The time t for the  circuit 
t = np.linspace(0, 4, 10000) # Time array from 0 to 1 second

# f = 5 # Frequency in Hz 
# V_in = V0 * np.sign(np.sin(2 * np.pi * f * t)) # Square wave input voltage  

#initial conditons for the R_L and R_C circuits 
V_RL_initial = 0 # Initial voltage across the inductor in R_L circuit 
V_RC_initial = 0 # Initial voltage across the capacitor in R_C circuit

# Charging and discharging of the R_L circuit
V_RL = V0 * (1 - np.exp(-t / tau_L )) # Charging condition of the capacitor in R_L circuit
V_RL_discharge = V0 * np.exp(-t / tau_L) # Discharging condition of the capacitor in R_L circuit

# Charging and discharging of the R_C circuit 
V_RC = V0 * (1 - np.exp(-t / tau_C )) # Charging condition of the capacitor in R_C circuit
V_RC_discharge = V0 * np.exp(-t / tau_C) # Discharging condition of the capacitor in R_C circuit

#Plotting the transient response of the R_L circuit 
plt.figure(figsize=(12, 6)) 
plt.subplot(2,1,1)
plt.plot(t, V_RL, label='R_L Circuit Charging', color='blue')
plt.plot(t, V_RL_discharge, label='R_L Circuit Discharging', color='cyan')
plt.title('Trasient Response of R_L Circuit')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)') 
plt.grid(True) 
plt.legend(loc = "upper right",bbox_to_anchor=(1.1,1))



#Plotting the transient response of the R_C circuit
plt.subplot(2,1,2)
plt.plot(t, V_RC, label='R_C Circuit Charging', color='blue')
plt.plot(t, V_RC_discharge, label='R_C Circuit Discharging', color='cyan')
plt.title('Trasient Response of R_C Circuit')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)') 
plt.grid(True) 
plt.legend(loc = "upper right",bbox_to_anchor=(1.1,1))
plt.tight_layout()
plt.show()



