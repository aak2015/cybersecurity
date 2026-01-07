# auth_v0

The attack on auth_v0 was fairly straightforward since the passwords were stored in a text file by the system. Furthermore, since the passwords were stored in plaintext, it was easily possible to find the credentials for any user without much effort and login to the system as another user.  
This worked because of a lack of credential securing by the program before the passwords were stored away.

# auth_v1

Auth v1 used bcrypt to salt and hash the passwords. As a result, accessing the file containing the credentials did not result in being able to access the accounts. Furthermore, two accounts with the same password will have a different hash and therefore attackers cannot tell if two passwords are the same or not merely by looking at the file of encrypted passwords.
However - attackers can brute force the system as it currently stands. The system has no rate limiting or lockout after a certain number of guesses, so it is highly possible for it to be exploited.
Brute force still works - using a dictionary attack with a list of passwords, we can find the password using the dictionary_attack.py script:

Password found: password123 in 1.3710 seconds and 3 attempts.

