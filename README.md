# INET4031 Add Users Script and User List
# Program Description
This program is a command-line Python tool that exists to automate the creation of Linux user accounts in bulk. Instead of running adduser, setting passwords, and assigning groups for each user, this script reads a structured input file and performs all account creation steps automatically. It processes the input, validates it, extracts user info, and constructs the system commands to create the user, set the password, and assign the new user to their groups. The script is designed to behave like a Unix command by reading from standard input (stdin), making it usable for input redirection with pipelines.
# Program User Operation
To use the program, the user needs to prepare an input file containing one user entry per line. Each line must follow the expected format. The script is executed from the command line along with the input file redirected into the program using the < opperator. When executed the script reads each line from stdin, skips comments and improper entries, extracts user info, creates the account, sets the password, and assigns the user to whatever groups were specified.
# Input File Format
Each non-comment line in the input file must have exactly 5 colon seperated fields in the following order. username:password:lastname:firstname:group1,group2,group3
if the user is not a member of a group then use - to signify no group.
# Command Execution
The command can be executed with sudo ./create-users.py < create-users.input 
This assumes that the file has already been made executable.
# "Dry Run"
To run a "dry run" of this script start by commenting out the os.system(cmd) lines but leave their associated print statements uncommented. This can be used to verify that the input file was correctly formatted, the script is parsing the expected fields, and that the generated commands look correct. 
