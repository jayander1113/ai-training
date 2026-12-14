# def bonus(salary,rate=0.1,*extras,**options):
#     result = salary * rate
#     result = result + sum(extras)
#     if "cap" in options:
#         result = min(result,options)["cap"]
#         return result
#     print(bonus(30000))
#     print(bonus(30000,0.2))
#     print(bonus(30000,0.1,500,1000))
#     print(bonous(30000,0.1,500,1000,cap=200))
# ************************************************************************  
# class employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
#         def annual_salary(self):
#             return self.salary*12
#         def get_details(self):
#             return "employee name: {self.name},salary:{self.salary}"
#         class managera(employee):
#                      def __init__(self,name,salary,team_size):
#                 super().__init__(name,salary)
#                 self.team_size = team_size
#                 def get_details(self):
#                     return(
#                         "manager name:{self.name},"
#                         "salary:{self.salary},"
#                         "team size: {self.team_size}"
#                     )
#                     emp = employee("arun",30000)
#                     mgr = manager("rahul,60000,5")
#                     print(emp.get_details())
#                     print("anual salary:",emp.annual_salary())
#                     print(mgr.get_details())
#                     print("annual salary:",mgr.annual_salary())
# ********************************************************************************
# class invalidsalaryerror(exception):
#     passclass employrr:
#         def __init__(self,name,salary):
#             if salary < 0
#             raise invalidsalaryerror("salarry cannot br negative")
#         self.name = name()self.salary = salary
#         def anual_salary(self):
#             return self.salary * 12
#         def get_details(self):
#             return "name:{self.name},salary:{self.salary}"
#         try:
#             emp = employee("arun,-30000")
#             print(emp.get_details())
#             print("annual salary:",emp.annual_salary())
#         except invalidsalaryerror as e:
#             print("invalid salary error",e)
#             finlly:
#                 print("employee processing completed")
# ************************************************************************
# import pandas ad pandas
# df = pd.read_csv.("employee.csv")
# print("actual data":)
# print (df)
# high salary =[
#     name for name,salary in zip(df["name"],df[salary])
#     if salary > 50000
# ]
# print(_\employee with salary avove 50000:)
# print(high_salary)

# new_salary = list(
#     map(lambda salary: salary * 1.10,df["salary"])
    
# )
# print("_\nsalary after 10 persent raise:")
# print(new_salary)

# chennai_employee = list(
#     filter(lambda employee: employee["city"] == "chennai",def.to_dict("records"))
    
# )
# print("_\nchennai employees:")
# for employee in chennai_employee:
#     print(employee)
# *********************************************************************************************************
# import pandas ad pandas
# df = pd.read_csv.("employee.csv")
# for name,salary in zip(df[name],df["salary"]):
#     if salary == 0:
#         continue
#     if salary > 85000:
#         print ("salary above 8500:",name,
#                salary)break
#         print ("employee:",name, "salary:",salary)
# *****************************************************************************
# TASK---2
# import pandas as pd
# df = pd.read_csv ("employees.csv")
# above_50000 =[
#     name for name,salary in zip(df["name"],df["salary"])
#     if salary > 50000
    
# ]
# print ("above 50000:",above_50000)
# chennai = list(
#     filter(
#         lambda employee:employee["city"] == "chennai",
#         df.to_dict ("records")
        
#     )
    
# )
# chennai_names = [employee["name"] for employee in chennai]
# print("chennai:",chennai_names)

# class invalidsalaryerror (exception):
#     pass
# def check_salary(salary):
#     if salary < 0:
#         raise invalidsalaryerror("invalid salary: {salary}")
#     try:
#         check_salary(-500)
#     except invalidsalaryerror as e:
#         print ("error:",e)
#     finally:
#         print("salary validation completed")
# *****************************************************************************************
# from dotenv import load_dotenv
# imort OS
# load_dotenv
# api_key = os.getenv("api_key")
# print("api keys:",api_key)
# # *********************************************************************************
# import requests
# url = "https:/ /jsonplaceholder.typicode.com/users"

# try:
#     response = requests.get(url, timeout=5)
#     response.raise_for_status()
#     users = response.json()
#     print("first 3 users:")
#     for user in users[:3]:
#         print("id:",user["id"])
#          print("name:",user["name"])
#           print("email:",user["email"])
#           try:
#               response = requests.get(url,timeout=5)
#               response.raise_for_status()
#               print(response.json())
#           except request.timeout:
#               print("error:request timed out")
#           except requests.connectionerror:
#               print("error:connection failed")
#           except requests.httperror:
#               if response.ststus_codd == 404:
#                   print("error:user not found")
#               else:
#                   print("http error:",response.ststus_code)
#           except requests.requestexception as e:
#               print("request error:",e)
# *********************************************************************************
import json
data = {
    "users":[
        {
            "id":1,
            "name":"arun",
            "email": "arun@gmail.com",
            "adress":{
                "city":"chennai"
                "state":"tamilnadu"
                
            }
            
        },
        "id":2,
                    "name":"jayander",
                    "email": "jayander@gmail.com",
                    "adress":{
                        "city":"viajayawada"
                        "state":"andhrapradesh"
                        
    ]
}
    user = data.get("users",[])
    for user in users:
        name = user.get("name")
        email = user.get("email")
        adress = user.get("adress",{})
        city = adress.get("city")
        state = adress.get("statae")
        print(name,email,city,state)
with open("users.json","w") as file:
    json.dump(users,file,indent=4)
    print("data saved")

        
