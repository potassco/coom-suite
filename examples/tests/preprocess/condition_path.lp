coom_structure("product").
coom_feature("product","b","Bool",1,1).
coom_feature("product","x","num",1,1).
coom_range("product","x",0,2).

coom_behavior(0).
coom_context(0,"product").
coom_condition(0,0,"b=True").
coom_binary("b=True","b","=","True").
coom_path("b",0,"b").
coom_constant("True","str").
coom_require(0,"x=2").
coom_binary("x=2","x","=","2").
coom_path("x",0,"x").
coom_constant("2","int").
