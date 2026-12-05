function hello(name){
    console.log("Hello "+ name); 
}

function sleepIn(weekday, vacationday){
    return (!weekday || vacationday)
}

function monkeyTrouble(aSmile, bSmile){
    return (aSmile && bSmile) || (!aSmile || !bSmile)
}

function stringTimes(str, n){
    returnStr ="";
    i=0;
    while(i<n){
        returnStr += str;
        i++
    }
    return returnStr;
}