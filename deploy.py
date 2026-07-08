import paramiko

HOST = "3.109.60.1"
USERNAME = "ubuntu"
KEY = "BhargavKeyPair.pem"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

client.connect(
    hostname=HOST,
    username=USERNAME,
    key_filename=KEY
)

command = "cd /home/ubuntu/aws-python-deployment-demo && git pull && python3 app.py"

stdin, stdout, stderr = client.exec_command(command)

print(stdout.read().decode())
print(stderr.read().decode())

client.close()

print("Deployment Completed")