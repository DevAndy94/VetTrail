# VetTrail

Find your starting point for VA benefits and services

VetTrail is an independent resource navigator for U.S. veterans. It links to six official VA.gov resources:

- [Disability compensation](https://www.va.gov/disability/)
- [Education benefits](https://www.va.gov/education/)
- [Housing assistance](https://www.va.gov/housing-assistance/)
- [Careers and employment](https://www.va.gov/careers-employment/)
- [VA health care](https://www.va.gov/health-care/)
- [VA forms](https://www.va.gov/forms/)

## Run locally

The app runs without an API key. Open Terminal in the project folder and run these commands:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

The first two commands create and activate the project's Python environment. The third installs Streamlit, and the fourth starts the app.

Open [http://127.0.0.1:8501](http://127.0.0.1:8501) in your browser. Press **Ctrl+C** in Terminal to stop the app. On later runs, activate the environment and start the app again.
