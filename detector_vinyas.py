import csv

def main():
    file_path = "data.csv"  # CSV file in same folder
    
    print("Reading CSV file...\n")
    
    with open(file_path, "r") as csvfile:
        reader = csv.DictReader(csvfile)  # Reads CSV with column headers
        
        # Print available column names
        print("Columns found in CSV:", reader.fieldnames, "\n")
        
        # Print each row
        for row in reader:
            print(row)  # Prints the whole row as a dictionary

if __name__ == "__main__":
    main()
