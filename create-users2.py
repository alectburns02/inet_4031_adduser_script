#!/usr/bin/python3

# INET4031
# Alec Burns
# March 24th, 2026
# March 24th, 2026

#os: used to run system commands adduser and passwd
#re: used to detect the comment lines using regular expressions
#sys: used to read input lines from standard input (stdin)
import os
import re
import sys

def get_dry_run():
    #Couldn't get any sort of workaround to work for allowing a command line while dealing with the redirect <
    if "--dry-run" in sys.argv:
        return True
    else:
        return False

def main():
    #Added Dry run mode that requires a command-line flag. 
    #New command is sudo ./create-users2.py --dry-run < create-users.input
    #Dry run mode causes no system commands to execute and instead has the script print the commands that would have run.
    dry_run = get_dry_run()

    for line in sys.stdin:
        #The match statement below is looking for the # character because it signifies a comment in the input and such input should not be attempted to be added as a user.
        match = re.match("^#",line)

        #Removes white space in the input and splits the line into the 5 expected fields using the : to delimit them.
        fields = line.strip().split(':')
 
        #The purpose of this if statement is to see if it is a match (a comment) or if there are not exactly 5 fields on the line. 
        #The code after this if statement expects there to be only 5 fields. No more and no less.
        #If the if statement is true then the for loop continues looking through the input file and completely skips the line.
        if match or len(fields) != 5:
            #If in dry run mode, this will print why a line was skipped.
            #If not in dry run mode this will not print to avoid clutter.
            if dry_run:
                if match:
                    print(f"[DRY RUN] Skipping comment line: {line.strip()}")
                else:
                    print(f"[DRY RUN] Error: Line does not contain 5 fields: {line.strip()}")
            continue

        #The purpose of these lines are to seperate out the username, password, and uses gecos to relate last and first name but flipped into the expected order.
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3],fields[2])

        #This split is being done to the groups to convert it into a python list for the rest of the processing.
        groups = fields[4].split(',')

        #This print statement is to display the status of the account by showing what account is being created for what username.
        print("==> Creating account for %s..." % (username))
        #This command is for building the username using the gecos info
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos,username)

        #Prints if in dry run mode, runs if normal
        if dry_run:
            print("[DRY RUN] Would run:", cmd)
        else:
            os.system(cmd)

        #The purpose of this print statement is to show the status of the password command
        print("==> Setting the password for %s..." % (username))
        #This command sets the user password in a non-interactive way to allow for automation.
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

        #Prints if in dry run mode, runs if normal
        if dry_run:
            print("[DRY RUN] Would run:", cmd)
        else:
            os.system(cmd)

        for group in groups:
            #If the group field isn't -, the code will assign the user to the group that they are expected to join.
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username,group))
                cmd = "/usr/sbin/adduser %s %s" % (username,group)
                #Prints if in dry run mode, runs if normal
                if dry_run:
                    print("[DRY RUN] Would run:", cmd)
                else:
                    os.system(cmd)

if __name__ == '__main__':
    main()
