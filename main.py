from pathlib import Path
import shutil
from datetime import datetime


# Recursively scan the input directory and classify supported files.
# Returns file counts and paths of CSV files.
def scan_directory(input_dir):
    #Initialize dictionary
    file_count = {".csv":0,".json":0,".txt":0}

    #List initialization
    csv_list = []
    if input_dir.is_dir():
        #Identify and classify files
        for f in input_dir.rglob('*'):
            if f.is_file():
                extension = f.suffix        #suffix is an attribute(property) vs is_file() is a method
                if extension in file_count:
                    file_count[extension] +=1
                    if extension == '.csv':
                        csv_list.append(f)
                        #print(f)
                        #print(csv_list)

                
        #Display individual files
        print('CSV Files',file_count['.csv'])
        print('JSON File',file_count['.json'])
        print('Text File',file_count['.txt'])

        print(f'Total files:{sum(file_count.values())}')
    else:
        print("Invalid Directory")
        return None
    return file_count, csv_list

# Create the destination directory, including missing parent directories.
# Return False if directory creation fails.
def prepare_output_directory(output_dir):
    #Validate Directory
    try:
        output_dir.mkdir(parents = True, exist_ok = True)
        print("Output Directory Valid/Created")
        return True
    except OSError as e:
        print(f"Output Directory Creation failed due to :{e}")
        return False


# Move CSV files while preventing overwrites and tracking movement outcomes.
def move_csv_files(csv_list, output_dir):
    #Counter Initailization
    #count = 0  #COUNTER
    relocated_count = skipped_count = failed_count = 0    #Relocated files counter #Skipped Files counter #Failed Files Counter
    for j in csv_list:
        destination_file = output_dir/j.name
        if destination_file.exists():
            skipped_count += 1
            print(f"Duplicate file: {j.name} - skipping")               # Skip files whose names already exist in the destination.
            continue
        # Handle individual file failures without interrupting the remaining moves.
        try:
            shutil.move(j, output_dir )
        except (OSError, shutil.Error) as e:
            failed_count += 1
            print(f"Failed to move: {j.name} due to error {e}")
        # Count a file as relocated only when shutil.move() succeeds.
        else:
            relocated_count += 1
            print(f"Moved Successfully: {j.name}")
    return relocated_count, skipped_count, failed_count


# Append execution details and movement statistics to the processing log.
def generate_report(file_count, relocated_count, skipped_count, failed_count, output_dir):
    report_path = output_dir/"logs"
    try:
        report_path.mkdir(parents = True, exist_ok = True)
        with open(report_path/"processing.txt", "a") as log_file:

            log_file.write(f"\n\n\n\nFile Processing Report\n-----------------------\nExecution Date: {datetime.now()}\n\nFiles Discovered\nCSV:{file_count[".csv"]}\nJSON:{file_count[".json"]}\nTXT:{file_count[".txt"]}\nTotal:{sum(file_count.values())}\nMovement Summary\nSuccessfully Relocated: {relocated_count}\nSkipped: {skipped_count}\nFailed: {failed_count}")
            if failed_count >=1:
                log_file.write("\n\nStatus: Completed with errors")
            else:
                log_file.write('\n\nStatus: Completed Successfully')
        
    except OSError as e:
        print(f"Report Generation failed due to Error: {e}")
        


if __name__ == "__main__":
    # Collect the input directory and discover supported files.

    # Stop execution if the input directory is invalid.

    # Prepare the destination before attempting file operations.

    # Generate the report only after the destination is prepared.
    input_dir = Path(input("Enter Directory:")) #create a Path object pointing to target folder
    scan_result = scan_directory(input_dir)
    relocated_count = skipped_count = failed_count = 0
    if scan_result is None:
        raise SystemExit("Stopping: Invalid input directory")
    else:
        file_count, csv_list = scan_result
        output_dir = Path(input('Enter Target directory:'))
        flag = prepare_output_directory(output_dir)
        if flag:
            
            relocated_count, skipped_count, failed_count = move_csv_files(csv_list, output_dir)
            generate_report(file_count, relocated_count, skipped_count, failed_count, output_dir)
    
    



    
    '''
    #Reading CSV files from Input folder
    for f in input_dir.rglob('*.csv'):
        print(f.name)
        count += 1

    #If no files in Input folder
    if count == 0 :
        print("No CSV files in folder")
    else:
        print(f"Total CSV files:{count}")
        '''

