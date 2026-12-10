#show .

#show include(X) : include(X), type(X,T), part(T), X != "root".

#show value(X,V)                 : value(X,val(CT,V)), type(X,T), CT = (string;int).
#show value(X,V)                 : value(X,val(float,float(V))), type(X,T), discrete(T,"float").
#show value(X,@pythonRound(V,P)) : value(X,val(float,float(V))), type(X,T), numeric(T,"float"), float_precision(T,P).

#script (python)
import constraint_handler as ch

def pythonRound(value,precision):
    float_value = float(value.string)
    return ch.myClorm.pytocl(str(round(float_value,precision.number)))
#end.
