import urllib.request
import urllib.error
import csv
from datetime import datetime

SECURITY_HEADERS = {
    "Strict-Transport-Security": "HTTPS connection security",
    "Content-Security-Policy": "Protection against unwanted scripts",
    "X-Content-Type-Options": "Prevents MIME type sniffing",
    "X-Frame-Options": "Protection against clickjacking",
    "Referrer-Policy": "Controls referrer information"
}


def check_website(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "SecurityHeaderChecker/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            headers = response.headers

            print("\nWebsite:", url)
            print("HTTP Status:", response.status)

            results = []

            for header, description in SECURITY_HEADERS.items():
                if header in headers:
                    status = "Present"
                else:
                    status = "Missing"

                print(f"{header}: {status}")
                results.append([
                    url, header, status, description
                ])

            return results

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)

    except TimeoutError:
        print("Request timed out.")

    except Exception as error:
        print("Error:", error)

    return []


def save_report(results):
    if not results:
        print("No results available to save.")
        return

    filename = "security_report.csv"

    try:
        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)

            if file.tell() == 0:
                writer.writerow([
                    "Website",
                    "Header",
                    "Status",
                    "Purpose"
                ])

            writer.writerows(results)

        print("\nReport saved successfully!")

    except OSError as error:
        print("Could not save report:", error)


def main():
    print("===== WEBSITE SECURITY HEADER CHECKER =====")

    url = input("Enter website URL: ").strip()

    if not url:
        print("Website URL cannot be empty.")
        return

    results = check_website(url)
    save_report(results)


if __name__ == "__main__":
    main()
