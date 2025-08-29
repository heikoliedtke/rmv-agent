# RMV API Python Client

This is a simple Python application that demonstrates how to interact with the [RMV API](https://www.rmv.de/hapi/swagger-ui).

## Setup

1.  **Clone the repository (if you haven't already):**

    ```bash
    git clone <repository-url>
    cd rmv-agent
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your API Key:**

    Open the `main.py` file and replace `"YOUR_ACCESS_ID"` with your actual RMV API `accessId`.

## Usage

To run the application, execute the following command:

```bash
python main.py
```

This will search for the location "Frankfurt" and print the results to the console.
