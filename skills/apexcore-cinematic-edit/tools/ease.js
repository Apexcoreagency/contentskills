// cubic-bezier(0.22,1,0.36,1) approximation via sampling
function bez(x1,y1,x2,y2){return function(x){if(x<=0)return 0;if(x>=1)return 1;let lo=0,hi=1,t;for(let i=0;i<30;i++){t=(lo+hi)/2;const cx=3*x1*t*(1-t)**2+3*x2*t*t*(1-t)+t**3;if(cx<x)lo=t;else hi=t}return 3*y1*t*(1-t)**2+3*y2*t*t*(1-t)+t**3}}
const E=bez(0.22,1,0.36,1);
function seg(t,a,b){return Math.min(1,Math.max(0,(t-a)/(b-a)))}
const F=1/30;
