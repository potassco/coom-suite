coom_structure("product").
coom_feature("product","storageNeeded","Bool",1,1).
coom_feature("product","bag","Bag",0,1).

coom_structure("Bag").
coom_feature("Bag","capacity","Capacity",1,1).

coom_enumeration("Capacity").
coom_attribute("Capacity","volume","int").
coom_option("Capacity", "B10").
coom_attribute_value("Capacity","B10","volume",10).
coom_option("Capacity", "B20").
coom_attribute_value("Capacity","B20","volume",20).
coom_option("Capacity", "B50").
coom_attribute_value("Capacity","B50","volume",50).
coom_option("Capacity", "B100").
coom_attribute_value("Capacity","B100","volume",100).

coom_behavior(0).
coom_context(0,"product").
coom_condition(0,0,"storageNeeded=True").
coom_binary("storageNeeded=True","storageNeeded","=","True").
coom_path("storageNeeded",0,"storageNeeded").
coom_constant("True","str").
coom_require(0,"bag.capacity.volume>=50").
coom_binary("bag.capacity.volume>=50","bag.capacity.volume",">=","50").
coom_path("bag.capacity.volume",0,"bag").
coom_path("bag.capacity.volume",1,"capacity").
coom_path("bag.capacity.volume",2,"volume").
coom_constant("50","int").
