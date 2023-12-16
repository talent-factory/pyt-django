import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Specify the file path
file_path = r'sensor/migrations/data_file.sgn'

# Initialize empty lists to store lines for CH1 and CH2
lines_ch1 = []
lines_ch2 = []
lines_ch3 = []
lines_ch4 = []

# Flags to indicate when to start storing lines for CH1 and CH2
store_ch1 = False
store_ch2 = False

# Read data from the file
with open(file_path, 'r') as file:
    for line in file:
        if line.startswith('===== CH1'):
            store_ch1 = True
            store_ch2 = False  # Reset CH2 flag when CH1 starts
        elif store_ch1 and not line.strip() and len(lines_ch1) >= 39:
            # Skip 39 lines after "===== CH1" and then start storing lines
            store_ch1 = False
        elif store_ch1:
            # Use try-except to handle lines that cannot be converted to float
            try:
                float_value = float(line.strip())
                lines_ch1.append(float_value)
            except ValueError:
                pass

        if line.startswith('===== CH2'):
            store_ch2 = True
            store_ch1 = False  # Reset CH1 flag when CH2 starts
        elif store_ch2 and not line.strip():
            # Stop storing lines for CH2 when an empty line is encountered
            store_ch2 = False
        elif store_ch2:
            # Use try-except to handle lines that cannot be converted to float
            try:
                float_value = float(line.strip())
                lines_ch2.append(float_value)
            except ValueError:
                pass

        if line.startswith('===== CH3'):
            store_ch2 = True
            store_ch1 = False  # Reset CH1 flag when CH2 starts
        elif store_ch2 and not line.strip():
            # Stop storing lines for CH2 when an empty line is encountered
            store_ch2 = False
        elif store_ch2:
            # Use try-except to handle lines that cannot be converted to float
            try:
                float_value = float(line.strip())
                lines_ch2.append(float_value)
            except ValueError:
                pass

        if line.startswith('===== CH4'):
            store_ch2 = True
            store_ch1 = False  # Reset CH1 flag when CH2 starts
        elif store_ch2 and not line.strip():
            # Stop storing lines for CH2 when an empty line is encountered
            store_ch2 = False
        elif store_ch2:
            # Use try-except to handle lines that cannot be converted to float
            try:
                float_value = float(line.strip())
                lines_ch2.append(float_value)
            except ValueError:
                pass

# Convert lines to DataFrames for CH1 and CH2
df_ch1 = pd.DataFrame({'Feedback Position [mm]': lines_ch1})
df_ch2 = pd.DataFrame({'MST Bit 4': lines_ch2})
df_ch3 = pd.DataFrame({'Position Error [mm]': lines_ch3})
df_ch4 = pd.DataFrame({'Feedback Velocity [mm/s]': lines_ch4})

# Convert jitter values to millimeters
df_ch1['Feedback Position [mm]'] = df_ch1['Feedback Position [mm]']
df_ch2['MST Bit 4'] = df_ch2['MST Bit 4']
df_ch3['Position Error [mm]'] = df_ch3['Position Error [mm]']
df_ch4['Feedback Velocity [mm/s]'] = df_ch4['Feedback Velocity [mm/s]']

# Add time vectors with adjusted resolutions for CH1 and CH2
time_resolution_ch1 = 0.0005
time_resolution_ch2 = 0.0005
time_resolution_ch3 = 0.0005
time_resolution_ch4 = 0.0005
df_ch1['Time [ms]'] = np.arange(0, len(df_ch1) , time_resolution_ch1)
df_ch2['Time [ms]'] = np.arange(0, len(df_ch2) , time_resolution_ch2)
df_ch3['Time [ms]'] = np.arange(0, len(df_ch3) , time_resolution_ch3)
df_ch4['Time [ms]'] = np.arange(0, len(df_ch4) , time_resolution_ch4)





# Create a single plot with multiple traces
fig = go.Figure()

# Add line plot for CH1
fig.add_trace(go.Scatter(
    x=df_ch1['Time [ms]'],
    y=df_ch1['Feedback Position [mm]'],
    mode='lines',
    name='Feedback Position [mm]',
))

# Add line plot for CH2
fig.add_trace(go.Scatter(
 x=df_ch2['Time [ms]'],
 y=df_ch2['MST Bit 4'],
 mode='lines',
 name='MST Bit 4',
))


# Add line plot for CH2
fig.add_trace(go.Scatter(
 x=df_ch3['Time [ms]'],
 y=df_ch3['Position Error [mm]'],
 mode='lines',
 name='Position Error [mm]',
))


# Add line plot for CH2
fig.add_trace(go.Scatter(
 x=df_ch4['Time [ms]'],
 y=df_ch4['Feedback Velocity [mm/s]'],
 mode='lines',
 name='Feedback Velocity [mm/s]',
))



# Set layout properties
fig.update_layout(
    title_text='Jitter and FFT over Time (CH1 and CH2)',
    xaxis_title='Time [ms]',
    yaxis_title='Jitter [nm]',
    showlegend=True,
)



# Show the combined plot
fig.show()
