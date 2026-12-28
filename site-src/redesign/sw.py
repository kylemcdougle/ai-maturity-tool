# test browsers have no graphics chip: let the moving photos run anyway
SW="const o=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,a){if(a)delete a.failIfMajorPerformanceCaveat;return o.call(this,t,a)}"
