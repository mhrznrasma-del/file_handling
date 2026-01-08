#write mode: "w" ---> creates/overwrites the file.

with open("profile.txt","w") as file:
  file.write("Hello,My name is Rashmi Maharjan.\n")
  file.write("It overwrites the file if it exists.")


  #"r" ---> read mode.
  with open("profile.txt","r") as file:
    content = file.read()
    print("Read mode output: ", content)

#"a" ---> append mode: adds new content.
with open("profile.txt", "a") as file:
  file.write("This line is added using append mode.")

#"r+" ---> read and write.
with open("profile.txt", "r+")as file:
  print("Before writing:", file.read())
  file.write("Updated content.")

#"w+" ---> write and read.
with open("newfile.txt", "w+")as file:
  file.write("This is w+ mode.")
  file.seek(0)
  print("Reading after writing:", file.read())

  #"a+" ---> Append and read mode.
  with open("profile.txt", "a+") as file:
    file.write("\nAdded a new line using a+ mode.")
    file.seek(10)
    print("Reading after appending.")
    print(file.read())


  