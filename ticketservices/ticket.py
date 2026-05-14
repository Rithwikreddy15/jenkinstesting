# from flask import Flask,jsonify
# import requests

# app=Flask(__name__)
# tickets=[ {"id":100,"issue":"slow internet","raisedon":"8-5-2026","user_id":1},
#     {"id":102,"issue":"id not showing","raisedon":"9-5-2026","user_id":2},
#     {"id":103,"issue":"login issue","raisedon":"10-5-2026","user_id":3},

    
#     ]

# @app.route('/hello', methods=['GET'])
# def hello():
#     return "helloteam testing jenkins"    

# @app.route('/tickets/users', methods=['get'])
# def viewTickets():
#     response=requests.get('http://localhost:9002/users')
#     return jsonify(response.json())


# @app.route('/ticket/user/<int:id>', methods=['GET'])
# def getUserByTicket(id):

#     for ticket in tickets:
#         if ticket['id'] == id:
#             user_id = ticket['user_id']
#             response = requests.get(f'http://localhost:9002/users/{user_id}')

#             return jsonify({
#                 "Ticket": ticket,"Raised By": response.json()
#             })

#     return jsonify({"message": "Ticket not found"})  


# @app.route('/tickets',methods=['get'])
# def getAllTickets():
#     return jsonify({"Tickets":tickets})

# @app.route('/tickets/<int:id>',methods=["get"])
# def getTicketById(id):
#     for ticket in tickets:
#         if ticket['id']==id:
#             return jsonify("Ticket",ticket)
#     return f"Ticket not found"

# if __name__=="__main__":
#     app.run(debug=True,port=9090,host="0.0.0.0")
    
from flask import Flask, jsonify
import requests

app = Flask(__name__)
tickets = [
    {"id": 100, "issue": "Slow internet", "raisedOn":'8-5-2026', "raisedBy":1},
    {"id": 120, "issue": "Cloud lab not working", "raisedOn":'5-5-2026', "raisedBy":1},
    {"id": 10, "issue": "Credentials changed", "raisedOn":'8-5-2026', "raisedBy":2}
    ]

@app.route('/tickets', methods=['GET'])
def getAllTickets():
    return jsonify({"Tickets": tickets})

@app.route('/tickets/<int:id>', methods=['GET'])
def getTicketById(id):
    for ticket in tickets:
        if ticket['id']==id:
            return jsonify("Ticket",ticket)
    return f"Ticket not found"    

@app.route('/tickets/users/ticket/<int:raisedBy>', methods=['get'])
def viewUserByTicketId(raisedBy):
    response=requests.get('http://userservice:9002/users')
    data=response.json()
    user_list = data["Users"] 
    for user in user_list:
        if user["id"] == raisedBy:
            return jsonify(user)
    return f'User not found for this ticket: {raisedBy}'

if __name__=='__main__':

        app.run(debug=True, port=9090, host="0.0.0.0")