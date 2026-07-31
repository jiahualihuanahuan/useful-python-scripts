import os

directory = r"C:\Users\jamli\OneDrive - mysecureportal\Working In Progress\Lift Out\Analysis\Scripts Analysis\ksh"
searchstring = 'IPSGROUPS'

for fname in os.listdir(directory):
    filepath = os.path.join(directory, fname)   # safer than + os.sep
    
    if os.path.isfile(filepath):
        try:
            # First try UTF-8 (most common)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                if searchstring in content:
                    print(f'Found "{searchstring}" in file: {fname}')
                    
        except UnicodeDecodeError:
            # If UTF-8 fails, try the most common alternatives
            try:
                with open(filepath, 'r', encoding='cp1252') as f:   # Windows-1252 (Excel default)
                    content = f.read()
                    if searchstring in content:
                        print(f'Found "{searchstring}" in file: {fname} (using cp1252)')
                        
            except UnicodeDecodeError:
                try:
                    with open(filepath, 'r', encoding='latin1') as f:   # Very forgiving
                        content = f.read()
                        if searchstring in content:
                            print(f'Found "{searchstring}" in file: {fname} (using latin1)')
                            
                except Exception as e:
                    print(f'Could not read file (unknown encoding): {fname} | Error: {e}')
                    
        except Exception as e:
            print(f'Unexpected error with file: {fname} | Error: {e}')


