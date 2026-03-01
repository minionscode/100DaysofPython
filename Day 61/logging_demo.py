# import logging
# logging.basicConfig(level=logging.INFO)
# logging.debug("Program started successfully.")
# logging.info("Program started")
# logging.warning("Program started")

import logging

logging.basicConfig(filename="app.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# logging.info("Program started")
# logging.debug("Program started successfully.")

def login(user):
    logging.info(f"{user} login attempt")
    if user == "admin":
        logging.info("Login successful")
    else:
        logging.error("Invalid credentials")
login("harshit")