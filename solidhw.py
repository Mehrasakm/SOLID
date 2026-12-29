# SRP
class regester:
    def save_data(self):
        pass
class Accountant:
    def make_report(self):
        pass
class posterDesiner:
    def design_poster(self):
        pass
    

# LSP
class Exporter :
    def export(self):
        return ' report'
class pdfexporter(Exporter):
    def export(self):
        return 'pdf report'
    
    
# DIP
class notification:
    def __init__(self , service):
        self.service = service
class fakeemail:
    def senf(self , message):
        print(message)
class emailservice:
    def send(self , message):
        pass
    def notify(self , message):
        self.service.send(message)
        
        
# shelter
# ocp
class payment:
    def pay(self):
        pass
class cardpayment(payment):
    def pay(self):
        print('paying by card')
class cashpayment(payment):
    def pay(self):
        print('paying by cash')
class paypalpayment(payment):
    def pay(self):
        print('paying by paypal')
        
        
