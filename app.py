import speedtest

def run_speed_test():
    print("Finding best server...")
    st = speedtest.Speedtest()

    st.get_best_server()

    print("Testing download speed...")
    download_speed = st.download() / 1_000_000  # Convert to Mbps

    print("Testing upload speed...")
    upload_speed = st.upload() / 1_000_000  # Convert to Mbps

    ping = st.results.ping

    print("\n--- Speed Test Results ---")
    print(f"Ping: {ping:.2f} ms")
    print(f"Download Speed: {download_speed:.2f} Mbps")
    print(f"Upload Speed: {upload_speed:.2f} Mbps")

if __name__ == "__main__":
    run_speed_test()
