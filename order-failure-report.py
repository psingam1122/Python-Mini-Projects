orders = [
    {
        "orderId": "ORD101",
        "service": "PAYMENT",
        "status": "FAILED",
        "amount": 500,
        "reason": "Card Declined"
    },
    {
        "orderId": "ORD102",
        "service": "INVENTORY",
        "status": "FAILED",
        "amount": 300,
        "reason": "Out of Stock"
    },
    {
        "orderId": "ORD103",
        "service": "PAYMENT",
        "status": "FAILED",
        "amount": 700,
        "reason": "Timeout"
    },
    {
        "orderId": "ORD104",
        "service": "SHIPPING",
        "status": "COMPLETED",
        "amount": 200,
        "reason": ""
    }
]
{
    "totalFailures": 3,
    "failedAmount": 1500,

    "failureByService": {
        "PAYMENT": {
            "count": 2,
            "amount": 1200,
            "orders": [
                {
                    "orderId": "ORD101",
                    "reason": "Card Declined"
                },
                {
                    "orderId": "ORD103",
                    "reason": "Timeout"
                }
            ]
        },

        "INVENTORY": {
            "count": 1,
            "amount": 300,
            "orders": [
                {
                    "orderId": "ORD102",
                    "reason": "Out of Stock"
                }
            ]
        }
    }
}

summary={
    "totalFailures":0,
    "failedAmount":0,
    "failureByService":{}    
}
for order in orders:
    orderId= order.get("orderId")
    service= order.get("service")
    status= order.get("status")
    amount= order.get("amount")
    reason= order.get("reason")
    if status =="FAILED":
        summary["totalFailures"]+=1
        summary["failedAmount"]+=amount
        if service not in summary["failureByService"]:
            summary["failureByService"][service]={
                "count": 0,
                "amount": 0,
                "orders": []
            }
        summary["failureByService"][service]["count"]+=1
        summary["failureByService"][service]["amount"]+=amount
        orderDetails={
            "orderId": orderId,
            "reason": reason
        }
        summary["failureByService"][service]["orders"].append(orderDetails)




print(summary)