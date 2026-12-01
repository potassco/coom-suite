% every bag is Green (w=1) by default, their sum has to be at least 6 (minimal bound 6, without the default 3)
% the default facts of the bags are only added at later bounds
coom_structure("product").
coom_feature("product","bags","Bag",0,#sup).

coom_structure("Bag").
coom_feature("Bag","color","Color",1,1).

coom_enumeration("Color").
coom_attribute("Color","w","int").
coom_option("Color", "Green").
coom_attribute_value("Color","Green","w",1).
coom_option("Color", "Red").
coom_attribute_value("Color","Red","w",2).

coom_behavior(0).
coom_context(0,"product").
coom_require(0,"sum(bags.color.w)>=6").
coom_binary("sum(bags.color.w)>=6","sum(bags.color.w)",">=","6").
coom_function("product","sum(bags.color.w)","sum","bags.color.w").
coom_path("bags.color.w",0,"bags").
coom_path("bags.color.w",1,"color").
coom_path("bags.color.w",2,"w").
coom_constant("6","int").

coom_behavior(1).
coom_context(1,"Bag").
coom_default(1,"color","Green").
coom_path("color",0,"color").
coom_constant("Green","str").
