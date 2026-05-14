# from flask import Flask, jsonify, request
# import requests

# app = Flask(__name__)
# users = [
#     {'id': 1, 'name': "Robert"},
#     {'id': 2, 'name': "Ruby"},
#     {'id': 3, 'name': "Donald"},
#     {'id': 4, 'name': "Lily"}
#     ]



# @app.route('/user/tickets/<int:id>', methods=['GET'])
# def getTicketsByUser(id):

#     response = requests.get('http://localhost:9090/tickets')
#     data = response.json()
#     all_tickets = data['Tickets']
#     user_tickets = []
#     for ticket in all_tickets:
#         if ticket['user_id'] == id:
#             user_tickets.append(ticket)

#     return jsonify({
#         "user_id": id,"tickets": user_tickets
#     })



# @app.route('/users', methods=['GET'])
# def getAllUsers():
#     return jsonify({"Users": users})

# @app.route('/users/<int:id>', methods=['GET'])
# def getUserById(id):
#     for user in users:
#         if user['id']==id:
#             return jsonify("User",user)
#     return f"User not found"    

# @app.route('/users/tickets', methods=['get'])
# def viewTickets():
#     response=requests.get('http://localhost:9090/tickets')
#     return jsonify(response.json())
    

# if __name__=='__main__':
#     app.run(debug=True, port=9002, host="0.0.0.0")



from flask import Flask, jsonify, request
import requests
import json

app = Flask(__name__)
users = [
    {'id': 1, 'name': "Robert"},
    {'id': 2, 'name': "Ruby"},
    {'id': 3, 'name': "Donald"},
    {'id': 4, 'name': "Lily"}
    ]

@app.route('/users', methods=['GET'])
def getAllUsers():
    return jsonify({"Users": users})

@app.route('/users/<int:id>', methods=['GET'])
def getUserById(id):
    for user in users:
        if user['id']==id:
            return jsonify("User",user)
    return f"User not found"    

@app.route('/users/tickets', methods=['get'])
def viewTickets():
    response=requests.get('http://ticketservice:9090/tickets')
    return response.json()

@app.route('/users/tickets/raisedBy/<int:id>', methods=['get'])
def viewTicketsRaisedBy(id):
    response=requests.get('http://ticketservice:9090/tickets')
    data=response.json()
    ticket_list = data["Tickets"] 
    tickets_by_user = []
    for ticket in ticket_list:
        if ticket["raisedBy"] == id:
            tickets_by_user.append(ticket)
    if len(tickets_by_user)>0:        
        return jsonify(tickets_by_user)
    else:
        return f'No tickets raised by user id: {id}'

if __name__=='__main__':
    #app.run(debug=True, port=9002)
        app.run(host="0.0.0.0", port=9002, debug=True)