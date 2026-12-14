document.documentElement.classList.add('js');
(function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mobnav');
  if(b&&m){b.addEventListener('click',function(){m.classList.toggle('open');b.setAttribute('aria-expanded',m.classList.contains('open')?'true':'false')});}
  var grid=document.querySelector('[data-gallery]');
  if(grid){
    var wrap=grid.closest('section')||document;
    var items=[].slice.call(wrap.querySelectorAll('.grid figure'));
    var tabs=[].slice.call(grid.querySelectorAll('[data-cat]'));
    var sub=[].slice.call(wrap.querySelectorAll('[data-sub]'));
    var subwrap=wrap.querySelector('[data-subwrap]');
    var more=wrap.querySelector('[data-more]');
    var state={cat:'all',sub:'all',shown:24};
    function match(el){
      if(state.cat!=='all'&&el.dataset.cat!==state.cat)return false;
      if(state.sub!=='all'&&el.dataset.sub!==state.sub)return false;
      return true;
    }
    function render(){
      var n=0;
      items.forEach(function(el){
        if(match(el)){n++;el.style.display=(n>state.shown)?'none':'';}
        else el.style.display='none';
      });
      if(subwrap)subwrap.style.display=(state.cat==='glass'||state.cat==='all')?'flex':'none';
      if(more)more.style.display=(n>state.shown)?'block':'none';
    }
    tabs.forEach(function(t){t.addEventListener('click',function(){
      tabs.forEach(function(x){x.classList.remove('on')});t.classList.add('on');
      state.cat=t.dataset.cat;state.sub='all';state.shown=24;
      sub.forEach(function(x){x.classList.toggle('on',x.dataset.sub==='all')});render();})});
    sub.forEach(function(t){t.addEventListener('click',function(){
      sub.forEach(function(x){x.classList.remove('on')});t.classList.add('on');
      state.sub=t.dataset.sub;state.shown=24;render();})});
    if(more)more.addEventListener('click',function(){state.shown+=24;render()});
    render();
  }

})();
