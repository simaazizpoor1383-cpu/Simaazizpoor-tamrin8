with open("sima azizpoor7.py") as f:
    print(f.read())
# بستن یک فایل
f=open("sima azizpoor7.py")
print(f.readline())
f.close
# 2
f=open("sima azizpoor7.py")
for line in f:
    print(line.strip())
f.close()
# بخش هایی از فایل که قابل خواندن میباشند
# کد زیر تعداد کاراکتر های مشخص شده از ابتدای فایل را می خواند
with open("sima azizpoor7.py") as f:            
 print(f.read(5))
print("..................")
with open("sima azizpoor7.py") as f: 
# با استفاده از کد زیر میتوان به کد های هر لاین از فایل دسترسی داشت 
 print(f.readline())
 print(f.readline())
print("..................")
with open("sima azizpoor7.py") as f:
#  با استفاده از کد زیر میتوان با پیمایش خطوط فایل کل فایل را خط به خط اجرا کرد 
 for x in f:
   print(x)
print("-----------------------------------------------------")
# نوشتن در فایل پایتون
with open("sima azizpoor7.py","a") as f:
 f.write("this is a calculator")
 with open("sima azizpoor7.py") as f:
   print(f.read())
print("-----------------------------------------------------")
# مجتوای موجود را باز نویسی کنید
with open("sima azizpoor7.py","w") as f:
 f.write("this is nice")
 with open("sima azizpoor7.py") as f:
   print(f.read())
print("-----------------------------------------------------")
# حذف فایل پایتون
import os
os.remove("sima azizpoor7.py")
print("-----------------------------------------------------")
# بررسی موجودیت یک فایل
import os
if os.path.exists("sima azizpoor7.py"):
  os.remove("sima azizpoor7.py")
else:
  print("the file dose not exist")
print("-----------------------------------------------------")
# حذف پوشه
# import os
# os.rmdir("my folder")
print("-----------------------------------------------------")
import datetime
x=datetime.datetime.now()
print(x)
print("-----------------------------------------------------")
# strftime()متد
from datetime import datetime
now=datetime.now()
print(now.strftime("%y-%m-%d %H:%M.%S"))
print(now.strftime("%B %Y"))
print(now.strftime("%A %I:%M %P"))
