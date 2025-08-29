import csv, json, re, sys

phone_re = re.compile(r'\b[6-9]\d{9}\b')
aadhaar_re = re.compile(r'\b\d{12}\b')
passport_re = re.compile(r'\b[A-Z][0-9]{7}\b')
upi_re = re.compile(r'\b[\w.\-]+@(upi|ybl|paytm)\b')
email_re = re.compile(r'\b[\w\.-]+@[\w\.-]+\.\w+\b')

def mask_phone(p):
    return p[:2] + "XXXXXX" + p[-2:]

def mask_aadhaar(a):
    return "XXXXXXXX" + a[-4:]

def mask_passport(p):
    return p[:-3] + "XXX"

def mask_upi(u):
    user, domain = u.split("@")
    return user[:2] + "XXX@" + domain

def mask_email(e):
    user, domain = e.split("@")
    return user[:2] + "XXX@" + domain

def mask_name(n):
    parts = n.split()
    return " ".join([p[0] + "XXX" for p in parts])

def process_record(record):
    data = json.loads(record["Data_json"])
    is_pii = False

    if "phone" in data and phone_re.match(str(data["phone"])):
        is_pii = True
        data["phone"] = mask_phone(str(data["phone"]))

    if "aadhar" in data and aadhaar_re.match(str(data["aadhar"])):
        is_pii = True
        data["aadhar"] = mask_aadhaar(str(data["aadhar"]))

    if "passport" in data and passport_re.match(str(data["passport"])):
        is_pii = True
        data["passport"] = mask_passport(str(data["passport"]))

    if "upi_id" in data and upi_re.match(str(data["upi_id"])):
        is_pii = True
        data["upi_id"] = mask_upi(str(data["upi_id"]))

    if "name" in data and "email" in data and email_re.match(str(data["email"])):
        is_pii = True
        data["name"] = mask_name(str(data["name"]))
        data["email"] = mask_email(str(data["email"]))

    if "address" in data:
        is_pii = True
        data["address"] = "[REDACTED_PII]"

    return {
        "record_id": record["record_id"],
        "redacted_data_json": json.dumps(data),
        "is_pii": str(is_pii)
    }

def main():
    infile = sys.argv[1]
    outfile = "redacted_output.csv"
    with open(infile, newline='') as csvfile, open(outfile, "w", newline='') as out:
        reader = csv.DictReader(csvfile)
        fieldnames = ["record_id", "redacted_data_json", "is_pii"]
        writer = csv.DictWriter(out, fieldnames=fieldnames)
        writer.writeheader()
        for row in reader:
            outrow = process_record(row)
            writer.writerow(outrow)

if __name__ == "__main__":
    main()
