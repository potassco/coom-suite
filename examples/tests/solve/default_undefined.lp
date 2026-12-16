constraint(("root.bag",0),"lowerbound").
constraint(("root.bag[0].w",1),"lowerbound").
constraint(("root.x",1),"lowerbound").
default("root.x[0]","root.bag[0].w[0]").
type("root","product").
type("root.x[0]","product.x").
type("root.bag[0]","Bag").
type("root.bag[0].w[0]","Bag.w").
index("root.bag[0]",0).
index("root.bag[0].w[0]",0).
index("root.x[0]",0).
numeric("Bag.w","int").
numeric("product.x","int").
parent("root.bag[0]","root").
parent("root.bag[0].w[0]","root.bag[0]").
parent("root.x[0]","root").
part("Bag").
part("product").
range("Bag.w",0,1).
range("product.x",0,1).
set("root.x","root.x[0]").
set("root.bag","root.bag[0]").
set("root.bag[0].w","root.bag[0].w[0]").


% numeric("product.x","int").
% numeric("Bag.w","int").
% range("product.x",0,1).
% range("Bag.w",0,1).
% type("root","product").
% type("root.x[0]","product.x").
% type("root.bag[0]","Bag").
% type("root.bag[0].w[0]","Bag.w").
% index("root.x[0]",0).
% index("root.bag[0]",0).
% index("root.bag[0].w[0]",0).
% parent("root.x[0]","root").
% parent("root.bag[0]","root").
% parent("root.bag[0].w[0]","root.bag[0]").
% constraint(("root.x",1),"lowerbound").
% constraint(("root.bag",0),"lowerbound").
% constraint(("root.bag[0].w",1),"lowerbound").
% set("root.x","root.x[0]").
% set("root.bag","root.bag[0]").
% set("root.bag[0].w","root.bag[0].w[0]").
% part("product").
% part("Bag").
% default("root.x[0]","root.bag[0].w[0]").
