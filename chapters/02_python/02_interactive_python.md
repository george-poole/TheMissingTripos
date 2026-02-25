# iPython Tips & Tricks

**Problem** 

You are debugging an imported Python package and editing its source code. You want to avoid restarting the iPython notebook repeatedly.

**Solution**

```
%load_ext autoreload

%autoreload 2
``` 
