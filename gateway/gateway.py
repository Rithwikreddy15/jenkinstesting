from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/gateway/tickets', methods=['GET'])
def getAllTickets():
        response=requests.get('http://ticketservice:9001/tickets')
        #return jsonify({"Tickets": response})
        return response.json()

@app.route('/gateway/users', methods=['GET'])
def getAllUsers():
        response=requests.get('http://userservice:9002/users')
        #return jsonify({"Users": response})
        return response.json()

if __name__=='__main__':
    #app.run(debug=True, port=9000)
        app.run(debug=True, port=9000, host="0.0.0.0")