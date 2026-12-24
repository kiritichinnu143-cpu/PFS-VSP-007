'''
Encapsulation,Inheritance,Polymorphism
Abstraction---> it is a process of hiding unnecessary and only
showing only required details .. its is mainly used in Modules by taking
help of built-in module --->abc module -->ABC Class
IT seperate what an object does from how it does,making large
codebases easier to understand,maintain and scale..


#Now let us take a scenario of Instagram-->upload photo,video
#make reel...
import abc
#print(dir(abc))
from abc import ABC,abstractmethod
class Content(ABC):
    @abstractmethod
    def upload(self):
        pass
class photo(Content):
    def upload(self):
        print(f'Photo is uploading')
        print(f'Compressing photo')
        print(f'Uploaded Photo with captions')
    #pass
class video(Content):
    def upload(self):
        print(f'Encoding the video')
        print(f'encoding the video')
        print(f'Video is comperssed without losing quality and')

#Payment Scenario
from abc import ABC,abstractmethod
class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass  #subclass must define different payment option
    def receipt(self,amount):
        #Concrete method shared by all subclasses
        print(f'Processed Payment of {amount}')
class UPIPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Connecting to UPI gateway for {amount}...')
        self.receipt(amount)
class CardPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Authorizing card for {amount}')
        self.receipt(amount)
upi = UPIPayment()
upi.pay(1000)
card = CardPayment()
card.pay(5500)

#Abstraction ----> Hides implementation functionality and shows only relevant
#What the object does
#Encapsulation ---> Bundles the data and methods together while
#Restricting direct access...   -----> How the data is protected...
'''
