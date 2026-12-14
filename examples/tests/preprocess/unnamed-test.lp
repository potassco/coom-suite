coom_structure("product").
coom_feature("product","bag","Bag",2,2).

coom_structure("Bag").
coom_feature("Bag","capacity","Capacity",1,1).

coom_enumeration("Capacity").
coom_attribute("Capacity","volume","int").
coom_option("Capacity", "B50").
coom_attribute_value("Capacity","B50","volume",50).
coom_option("Capacity", "B100").
coom_attribute_value("Capacity","B100","volume",100).

coom_behavior(0).
coom_context(0,"product").
coom_require(0,"bag.capacity.volume=100").
coom_binary("bag.capacity.volume=100","bag.capacity.volume","=","100").
coom_path("bag.capacity.volume",0,"bag").
coom_path("bag.capacity.volume",1,"capacity").
coom_path("bag.capacity.volume",2,"volume").
coom_constant("100","int").
