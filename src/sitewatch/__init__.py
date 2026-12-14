import sys
from pathlib import Path

from dotenv import load_dotenv

from sitewatch.checker import check_all
from sitewatch.config import load_config
from sitewatch.notify import send_email


def main() -> None:
    load_dotenv()
    path = Path("config.yaml")

    successes = []
    failures = []
    email_string = ""

    result = load_config(path)

    sites = check_all(result)

    for lfdnr, key in enumerate(sites):
        if not key.up:
            failures.append(
                {
                    "id": lfdnr,
                    "name": key.name,
                    "up": key.up,
                    "status": key.status_code,
                    "error": key.error,
                }
            )
        else:
            successes.append(
                {"id": lfdnr, "name": key.name, "up": key.up, "status": key.status_code}
            )

    if successes:
        print("All sites that have succeeded:")
        email_string += "All sites that have succeeded:\n"

        for key in successes:
            print(key["id"], key["name"], key["up"], key["status"])
            email_string += f"{key['id']} {key['name']} {key['up']} {key['status']}\n"
    else:
        print("No sites have succeeded!")
        email_string += "No sites have succeeded!"

    if failures:
        print("\nAll sites that have failed:")
        email_string += "\nAll sites that have failed:\n"
        for key in failures:
            print(key["id"], key["name"], key["up"], key["status"], key["error"])
            email_string += f"{key['id']} {key['name']} {key['up']} {key['status']} {key['error']}\n"
    else:
        print("\nNo sites have failed!")
        email_string += "\nNo sites have failed!"

    if failures:
        try:
            send_email(
                subject=f"sitewatch: {len(failures)} site(s) that are not available",
                body=email_string,
            )
        except OSError as exc:
            print("Email could not be sent:", exc)
            sys.exit(1)
