coom_structure("product").
coom_feature("product","enabled","Bool",1,1).
coom_feature("product","wheel","Wheel",1,1).

coom_enumeration("Wheel").
coom_attribute("Wheel","size","int").
coom_option("Wheel","Small").
coom_attribute_value("Wheel","Small","size",-2).
coom_option("Wheel","Large").
coom_attribute_value("Wheel","Large","size",1).

coom_behavior(0).
coom_context(0,"product").
coom_combinations(0,0,"enabled").
coom_combinations(0,1,"wheel.size").
coom_path("enabled",0,"enabled").
coom_path("wheel.size",0,"wheel").
coom_path("wheel.size",1,"size").
coom_allow(0,(0,0),"True").
coom_allow(0,(1,0),"-2").
coom_unary("-2","-","2").
coom_allow(0,(0,1),"False").
coom_allow(0,(1,1),"1").
