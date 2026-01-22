import streamlit as st
import subprocess
import pandas as pd

st.title("Edge Impulse Real-Time Classification Stream")

st.sidebar.header("Configuration")
serial_port = st.sidebar.text_input("Serial Port", "COM3")
start_button = st.sidebar.button("Start Streaming")

if start_button:
    process = None
    print("▶ Start button clicked, trying to launch runner…")

    # Attempt to start the Edge Impulse runner
    try:
        process = subprocess.Popen(
    [r"C:\Users\rosha\AppData\Roaming\npm\edge-impulse-run-impulse.cmd",
     "--serial-port", serial_port],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

        print(f"✔ Successfully launched subprocess for port {serial_port}")
    except Exception as e:
        print(f"‼ Failed to launch subprocess: {e}")
        st.error(f"Error starting: {e}")

    if process:
        print("▶ Entering main read‐loop…")
        try:
            st.write(f"Streaming from port: **{serial_port}**")
            chart_placeholder = st.empty()
            status_placeholder = st.empty()

            for line in process.stdout:
                print("   ↳ Read a line from stdout:", line.rstrip())
                if "#Classification results:" in line:
                    print("   ↳ Detected “#Classification results:” marker")
                    data = {}
                    for i in range(5):
                        cls_line = next(process.stdout).strip()
                        print(f"      · Parsing line {i+1}: {cls_line}")
                        parts = cls_line.split(":")
                        if len(parts) == 2:
                            label = parts[0].strip()
                            value = float(parts[1].strip())
                            data[label] = value

                    df = pd.DataFrame.from_dict(data, orient="index", columns=["Probability"])
                    print("   ↳ Constructed DataFrame:", df.to_dict())

                    chart_placeholder.bar_chart(df)
                    status_placeholder.table(df)

            print("⚠ Edge Impulse runner process has exited the loop.")
            st.warning("The Edge Impulse runner process has exited.")
        except Exception as e:
            print(f"‼ Exception inside streaming loop: {e}")
            st.error(f"Error streaming data: {e}")
