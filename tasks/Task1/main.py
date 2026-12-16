
import os
from datetime import datetime

def get_user_input():

    names = input(
        "Enter file names separated by commas: "
    )

    file_names = [p.strip().strip('"') for p in names.split(",")]

    return [n for n in file_names if n]

def get_file_information(file_names):

    file_details = []
    found_names=set()
    search_location=os.path.expanduser("~")

    for root,dirs,files in os.walk(search_location):
        dirs[:]=[
            d for d in dirs 
            if d not in ["node_modules",".git","__pycache__"]
        ]
        
        for filename in files:
            requested_names = {name.lower() for name in file_names}
            if filename.lower() in requested_names:
                path=os.path.join(root,filename)

                try:
                    
                    file_stats = os.stat(path)

                    file_info = {
                        "File Name": filename,

                        "File Path": os.path.abspath(path),

                        "File Size (KB)": round(
                            file_stats.st_size / 1024, 2
                        ),

                        "Created Date": datetime.fromtimestamp(
                            file_stats.st_ctime
                        ).strftime("%Y-%m-%d %H:%M:%S"),

                        "Last Modified Date": datetime.fromtimestamp(
                            file_stats.st_mtime
                        ).strftime("%Y-%m-%d %H:%M:%S")
                    }

                    file_details.append(file_info)
                    found_names.add(filename.lower())

                    print("Found: ",filename)

                except OSError:
                    print(f"Cannot access: {path}")
        if len(found_names)==len(set(n.lower for n in file_names)):
            break
    for name in file_names:
        if name.lower() not in found_names:
            print("File not found:", name)

    return file_details


def display_file_information(file_details):

    for index, file in enumerate(file_details, start=1):

        print(f"\n--- File {index} ---")

        for key, value in file.items():
            print(f"{key}: {value}")


if __name__ == "__main__":

    file_names = get_user_input()

    details = get_file_information(file_names)

    display_file_information(details)

    print("\nTotal files found:", len(details))


