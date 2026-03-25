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

def main():
    for line in sys.stdin:

        #The match statement below is looking for the # character because it signifies a comment in the input and such input should not be attempted to be added as a user.
        match = re.match("^#",line)

        #Removes white space in the input and splits the line into the 5 expected fields using the : to delimit them.
        fields = line.strip().split(':')
 
        #The purpose of this if statement is to see if it is a match (a comment) or if there are not exactly 5 fields on the line. 
        #The code after this if statement expects there to be only 5 fields. No more and no less.
        #If the if statement is true then the for loop continues looking through the input file and completely skips the line.
        if match or len(fields) != 5:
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

        #The print statement here is for doing a dry run of the code.
        #To do a dry run of the code, comment out all of the os.system(cmd) commands but leave the print(cmd) commands.
        #For the code to function as intended. Uncomment the os.system(cmd) command.
        print(cmd)
        os.system(cmd)

        #The purpose of this print statement is to show the status of the password command
        print("==> Setting the password for %s..." % (username))
        #This command sets the user password in a non-interactive way to allow for automation.
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

        #The print statement here is for doing a dry run of the code.
        #To do a dry run of the code, comment out all of the os.system(cmd) >
        #For the code to function as intended. Uncomment the os.system(cmd) command.
        print(cmd)
        os.system(cmd)

        for group in groups:
            #If the group field isn't -, the code will assign the user to the group that they are expected to join.
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username,group))
                cmd = "/usr/sbin/adduser %s %s" % (username,group)
                #The print statement here is for doing a dry run of the code.
                #To do a dry run of the code, comment out all of the os.system(cmd) >
                #For the code to function as intended. Uncomment the os.system(cmd)
                print(cmd)
                os.system(cmd)

if __name__ == '__main__':
    main()
