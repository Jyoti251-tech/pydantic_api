# ------------Import all the frameworks-------------
from pydantic import BaseModel ,Field
from langchain_core.tools import BaseTool
import requests

# --------create a function and inherit with Basemodel method of langchain 
class currencyInput(BaseModel):
    amount :float = Field(description= "The amount of money to convert ")
    from_currency:str= Field(description="The currency we coverting from ex : INR")
    to_currency:str= Field(desciption="the currency we covverting into ex: USD")


#  ---------Create a class tool for the program relacing the @tool for more security

class currencyConverterTool(BaseTool):
    name : str = "currency_converter " ,
    description:str = "convert an amount from one currency to another one using live exchange rate " ,
    args_schema:type[BaseModel] = currencyInput

# using a default _run() function for the tool calling
    def _run(self,amount:float,from_currency:str,to_currency:str):

 #-----------Url from the exhangerate.com web to---------------- 
        url=f"https://v6.exchangerate-api.com/v6/581ddb7287b800649a1d936c/latest/{from_currency}"
        response=requests.get(url)

        data=response.json()
        rates=data.get("conversion_rates")


# ------To check the satus of header is okay or not-------------


        # satus= response.status_code
        # rate_from=rates.get(from_currency)
        rate_to=rates.get(to_currency)
# ----------kinda formula to find dallor rate ------------
        converted_amount=amount*rate_to
        return converted_amount

# ----------Object creation for the function calling---------
currency_tool=currencyConverterTool()

# ---------call object for the function ----------
result=currency_tool.invoke({
    "amount":20000,
    "from_currency":"INR",
    "to_currency":"USD"
})
# -----------print Final result ------------------
print("The amount is: - ",result)