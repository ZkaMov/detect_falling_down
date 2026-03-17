import requests
import threading

def check_esp32_status(ip, track_id, responses_dict):
    """
    Sends an asynchronous GET request to the ESP32 to trigger a voice prompt
    and waits for the status ('safe', 'danger', or 'pending').
    Once received, it updates the responses_dict[track_id].
    """
    url = f"http://{ip}/status"
    
    def _send():
        try:
            # Short timeout so we don't hold threads forever
            response = requests.get(url, timeout=2.0)
            if response.status_code == 200:
                # Expecting the ESP32 to return plain text "safe" or "danger"
                text_response = response.text.strip().lower()
                if text_response in ["safe", "danger"]:
                    responses_dict[track_id] = text_response
                    print(f"[*] ESP32 User Response for {track_id}: {text_response}")
                else:
                    # ESP32 might still be asking or waiting
                    pass
        except requests.exceptions.RequestException:
            pass

    # Run the request in a background thread
    thread = threading.Thread(target=_send)
    thread.daemon = True
    thread.start()
