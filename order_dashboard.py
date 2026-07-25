orders = [
    {
        "orderId": "ORD101",
        "customer": "Alice",
        "status": "FAILED",
        "amount": 500,
        "reason": "Payment Error"
    },
    {
        "orderId": "ORD102",
        "customer": "Bob",
        "status": "COMPLETED",
        "amount": 1000,
        "reason": ""
    },
    {
        "orderId": "ORD103",
        "customer": "Alice",
        "status": "COMPLETED",
        "amount": 300,
        "reason": ""
    },
    {
        "orderId": "ORD104",
        "customer": "Charlie",
        "status": "FAILED",
        "amount": 700,
        "reason": "Timeout"
    }
]
{
    "totalOrders": 4,
    "totalRevenue": 2500,

    "statusCount": {
        "FAILED": 2,
        "COMPLETED": 2
    },

    "failedOrders": [
        {
            "orderId": "ORD101",
            "reason": "Payment Error"
        },
        {
            "orderId": "ORD104",
            "reason": "Timeout"
        }
    ],

    "customerSummary": {
        "Alice": {
            "totalOrders": 2,
            "totalAmount": 800
        },
        "Bob": {
            "totalOrders": 1,
            "totalAmount": 1000
        },
        "Charlie": {
            "totalOrders": 1,
            "totalAmount": 700
        }
    }
}

summary={
    "totalOrders":0,
    "totalRevenue":0,
    "statusCount":{},
    "failedOrders":[],
    "customerSummary":{}
}
for order in orders:
    orderId=order.get("orderId")
    customer=order.get("customer")
    status=order.get("status")
    amount=order.get("amount")
    reason=order.get("reason")
    
    if customer not in summary["customerSummary"]:
        summary["customerSummary"][customer]={
            "totalOrders":0,
            "totalAmount":0
        }
    summary["totalOrders"]   +=1
    summary["totalRevenue"]+=amount 
    summary["customerSummary"][customer]["totalOrders"]+=1
    summary["customerSummary"][customer]["totalAmount"]+=amount
    orderDetails={
        "orderId":orderId,
        "reason":reason
    }
    if status not in summary["statusCount"]:
        summary["statusCount"][status]=0
    summary["statusCount"][status]+=1

    if status=="FAILED":
        summary["failedOrders"].append(orderDetails)
   
print(summary)

