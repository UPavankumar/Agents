from flask import Flask,request,jsonify   # Import Flask server, request reader, JSON response builder

import bank                               # Import our banking module to perform transfers

app=Flask(__name__)                       # Create Flask application instance

PRICE=200                                 # Define cost of protected resource


@app.route("/resource")                   # Create HTTP endpoint at /resource

def resource():                           # Function executed when endpoint is called

    paid=request.headers.get("PAYMENT")   # Read PAYMENT header sent by client agent

    if not paid:                          # If payment header missing
        
        return jsonify({                  # Return JSON error message
            
            "error":"Payment Required",   # Explain why request rejected
            
            "price":PRICE                 # Inform client about required amount
        
        }),402                            # Return HTTP status 402 (payment required)

    sender=paid.split(":")[0]             # Extract sender name from header format sender:amount

    amount=int(paid.split(":")[1])        # Extract numeric payment amount

    ok,msg=bank.transfer(sender,"agent_b",amount) # Attempt bank transfer from sender to merchant

    if not ok:                            # If transfer failed
        
        return jsonify({                  # Return failure reason
            
            "error":msg                   # Provide rejection message
        
        }),402                            # Return payment failure status

    return jsonify({                      # If payment successful
        
        "data":"RESOURCE_GRANTED"         # Deliver resource access confirmation
    
    }),200                                # Return HTTP success code


app.run(port=5000)                        # Start HTTP server on port 5000