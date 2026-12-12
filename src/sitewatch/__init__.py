from pathlib import Path

from sitewatch.checker import check_all
from sitewatch.config import load_config


def main() -> None:
    path = Path("config.yaml")

    successes = []
    failures = []
    email_string = ""

    result = load_config(path)

    sites = check_all(result)

    for lfdnr, key in enumerate(sites):
        if not key.up:
            failures.append(
                {"id": lfdnr, "name": key.name, "up": key.up, "status": key.status_code}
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
            print(key["id"], key["name"], key["up"], key["status"])
            email_string += f"{key['id']} {key['name']} {key['up']} {key['status']}\n"
    else:
        print("\nNo sites have failed!")
        email_string += "\nNo sites have failed!"
