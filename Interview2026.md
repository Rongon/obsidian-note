# js（20）

## 经典面试题
### **基础语法：**

#### var、let、const 有什么区别？（8点）
- 块级作用域：块作用域由 `{ }`包括，let和const具有块级作用域，var不存在块级作用域。
- 变量提升：var存在变量提升，let和const不存在变量提升，即在变量只能在声明之后使用，否在会报错。
- 全局属性：浏览器的全局对象是window，Node的全局对象是global。var声明的变量为全局变量，并且会将该变量添加为全局对象的属性，但是let和const不会。
- 重复声明：var声明变量时，可以重复声明变量，后声明的同名变量会覆盖之前声明的遍历。const和let不允许重复声明变量。
- 暂时性死区：在使用let、const命令声明变量之前，该变量都是不可用的。
- 初始值设置：在变量声明时，var 和 let 可以不用设置初始值。而const声明变量必须设置初始值。
- 重新赋值：let和const都是ES6新增的用于创建变量的语法。 let创建的变量是可以更改指针指向（可以重新赋值）。但const声明的变量是不允许改变指针的指向。
---
#### JavaScript 有哪些数据类型？如何判断数据类型？
	JavaScript共有八种数据类型，分别是 Undefined、Null、Boolean、Number、String、Object、Symbol、BigInt。

1. typeof（判断原始类型最常用）
```js
console.log(typeof 2);               // number
console.log(typeof true);            // boolean
console.log(typeof 'str');           // string
console.log(typeof []);              // object    
console.log(typeof function(){});    // function
console.log(typeof {});              // object
console.log(typeof undefined);       // undefined
console.log(typeof null);            // object
```
其中数组、对象、null都会被判断为object，其他判断都正确。

2. instanceof（判断引用类型，检测原型链）
`instanceof`可以正确判断对象的类型，其内部运行机制是判断在其原型链中能否找到该类型的原型。
```js
console.log(2 instanceof Number);                    // false
console.log(true instanceof Boolean);                // false 
console.log('str' instanceof String);                // false 
 
console.log([] instanceof Array);                    // true
console.log(function(){} instanceof Function);       // true
console.log({} instanceof Object);                   // true
```
可以看到，`instanceof`只能正确判断引用数据类型，而不能判断基本数据类型。`instanceof` 运算符可以用来测试一个对象在其原型链中是否存在一个构造函数的 `prototype` 属性。

3. Object.prototype.toString.call()（万能方法，最准确）
`Object.prototype.toString.call()` 使用 Object 对象的原型方法 toString 来判断数据类型：
```js
var a = Object.prototype.toString;
 
console.log(a.call(2));             //[object Number]
console.log(a.call(true));          //[object Boolean]
console.log(a.call('str'));         //[object String]
console.log(a.call([]));            //[object Array]
console.log(a.call(function(){}));  //[object Function]
console.log(a.call({}));            //[object Object]
console.log(a.call(undefined));     //[object Undefined]
console.log(a.call(null));          //[object Null]
```

4. `Array.isArray()`（专门判断数组）
```js
Array.isArray([])  // true
Array.isArray({})  // false
```
---
#### == 和 === 有什么区别？
	如果两边类型不一致，使用双等号判断时，则会进行强制类型转化后再进行比较；使用三等号判断时，不会做强制类型准换，直接返回 false。
---
#### null 和 undefined 有什么区别？（6点）

| 特性               | `undefined`                    | `null`                         |
| ---------------- | ------------------------------ | ------------------------------ |
| **语义**           | 变量已声明但**尚未赋值**                 | 变量已声明，但**故意设置**为空              |
| **产生场景**         | JS 引擎**自动**赋予                  | 开发者**手动**赋值                    |
| **`typeof` 结果**  | `'undefined'`                  | `'object'` (历史遗留 bug)          |
| **转换为数字**        | `NaN`                          | `0`                            |
| **`==` (宽松相等)**  | `undefined == null` 为 `true`   | `null == undefined` 为 `true`   |
| **`===` (严格相等)** | `undefined === null` 为 `false` | `null === undefined` 为 `false` |

---
### **函数和作用域**

#### 什么是闭包？闭包有什么作用？

概念：闭包是指一个内部函数可以访问其外部函数中声明的变量和参数，即使在外部函数已经执行完毕之后。

---
例子：
```js
function outer() {
  let count = 0; // 这是被闭包“捕获”的变量

  return function inner() {
    count++;
    console.log(count);
  };
}

const fn = outer();
fn(); // 1
fn(); // 2
```

```vue
<!-- 在组件中使用 -->
<script setup>
// useCounter.js —— 组合式函数
import { ref } from 'vue'

export function useCounter() {
  const count = ref(0)  // count 被闭包“保护”起来

  function increment() { count.value++ }
  function decrement() { count.value-- }

  return { count, increment, decrement }
}

const { count, increment } = useCounter()
// count 的值只能通过暴露的 increment/decrement 修改
// 外部无法直接篡改 count 的内部逻辑
</script>
```

```jsx
// useCounter.js —— 自定义 Hook
import { useState } from 'react'

export function useCounter() {
  const [count, setCount] = useState(0)

  function increment() { setCount(c => c + 1) }
  function decrement() { setCount(c => c - 1) }

  return { count, increment, decrement }
}

// 在组件中使用
function Counter() {
  const { count, increment, decrement } = useCounter()

  return (
    <div>
      <span>{count}</span>
      <button onClick={increment}>+</button>
      <button onClick={decrement}>-</button>
    </div>
  )
}
```

---
作用：
- **保护数据私有性，避免全局变量污染**：这是闭包最核心的能力。它可以创建私有的、外部无法直接访问的变量，只能通过暴露的特定函数来修改。
- **解决循环中的 `var` 历史问题**：在 `let` 出现前，用 `var` 在循环中创建函数会有经典的变量共享问题，闭包是当时的主流解决方案。
- **实现高阶函数和模块化**：JavaScript 的模块模式（Module Pattern）就是利用闭包来封装私有变量和公共 API。这也是现代前端框架中，组合式 API、自定义 Hook 等概念的基石。
- **函数柯里化**①：通过闭包来保存部分参数，返回需要剩余参数的新函数。
---
副作用：需要注意的是，被闭包引用的变量不会被垃圾回收，滥用可能导致**内存泄漏**。

**什么时候必须手动回收**：当**你无法通过“自然解除引用”来让闭包被回收**时，就需要手动干预。

典型场景：
```js
// 解除变量引用
let fn = outer()
fn = null  // 切断引用，闭包可被回收

// 清除定时器
let id = setInterval(() => {
  console.log('running')
}, 1000)
clearInterval(id)  // 不需要时清除

// 移除事件监听器
function handler() { 
    console.log('clicked') 
}
element.addEventListener('click', handler)

// 不需要时移除
element.removeEventListener('click', handler)
```
---
#### 箭头函数和普通函数的区别（7点）

总结对比表

| 特性              | 普通函数                     | 箭头函数                   |
| --------------- | ------------------------ | ---------------------- |
| **`this`**      | 动态绑定（调用时确定）              | 静态绑定（定义时继承外层作用域）       |
| **`arguments`** | 有                        | 无（用剩余参数 `...args` 替代）  |
| **构造函数**        | 可以 `new`                 | 不可以 `new`              |
| **`prototype`** | 有                        | 无                      |
| **语法**          | 需完整写 `{}` 和 `return`     | 简洁，可省略 `{}` 和 `return` |
| **改变 `this`**   | `call`/`apply`/`bind` 有效 | 无效                     |
| **生成器**         | 可以                       | 不可以                    |

---
1. `this` 绑定
这是**最重要**的区别，也是面试核心考点。

|               | 普通函数                    | 箭头函数                           |
| ------------- | ----------------------- | ------------------------------ |
| **`this` 指向** | **动态**，取决于调用方式（谁调用就指向谁） | **静态**，继承自**定义时**外层作用域的 `this` |

---
2. **call()、apply()、bind()不能改变箭头函数的this指向**
```js
var id = 'Global';
let fun1 = () => {
    console.log(this.id)
};
fun1();                     // 'Global'
fun1.call({id: 'Obj'});     // 'Global'
fun1.apply({id: 'Obj'});    // 'Global'
fun1.bind({id: 'Obj'})();   // 'Global'
```
---
3. `arguments` 对象
- **普通函数**：内部有 `arguments` 对象，包含所有传入的实参（类数组）。
- **箭头函数**：**没有** `arguments` 对象。如果需要访问参数，使用**剩余参数 `...args`**。
```js
function fn1() { console.log(arguments) }  // ✅ 有 arguments
const fn2 = () => { console.log(arguments) }  // ❌ ReferenceError: arguments is not defined

// 箭头函数替代方案
const fn3 = (...args) => { console.log(args) }  // ✅ 剩余参数
```
---
4. 构造函数
- **普通函数**：可以作为构造函数，用 `new` 调用，创建实例。
- **箭头函数**：**不能**用作构造函数，没有 `prototype` 属性。
```js
function Person(name) { this.name = name }
const p = new Person('Alice')  // ✅

const Person2 = (name) => { this.name = name }
const p2 = new Person2('Bob')  // ❌ TypeError: Person2 is not a constructor
```
---
5. `prototype` 属性
- **普通函数**：有 `prototype` 属性，指向一个对象（用于原型继承）。
- **箭头函数**：**没有** `prototype` 属性。
```js
function fn1() {}
console.log(fn1.prototype)  // { constructor: f }

const fn2 = () => {}
console.log(fn2.prototype)  // undefined
```
---
6. 语法简洁
- 如果没有参数，就直接写一个空括号即可
- 如果只有一个参数，可以省去参数的括号
- 如果有多个参数，用逗号分割
- 如果函数体的返回值只有一句，可以省略大括号
- 如果函数体不需要返回值，且只有一句话，可以给这个语句前面加一个void关键字。最常见的就是调用一个函数：
```js
let fn = () => void doesNotReturn();
```
---
7. 不能用作生成器
	箭头函数不能使用 `yield` 关键字，因此不能用作**Generator**函数②。
---
#### this 的指向规则是什么？
`this` 的指向取决于函数的**调用方式**，而不是定义方式（箭头函数除外）。规则按优先级从高到低如下：
1. `new` 绑定（最高优先级）
	用 `new` 调用函数时，`this` 指向新创建的实例对象。
```js
function Person(name) {
  this.name = name
}
const p = new Person('Alice')
console.log(p.name) // 'Alice'
```
---
2. 显式绑定（`call`、`apply`、`bind`）
	手动指定 `this` 指向。
```js
function greet() { console.log(this.name) }
const obj = { name: 'Bob' }
greet.call(obj)  // 'Bob'
```
---
3. 隐式绑定（对象方法调用）
	函数作为对象的方法被调用时，`this` 指向该对象。
```js
const obj = {
  name: 'Carol',
  sayName() { console.log(this.name) }
}
obj.sayName() // 'Carol'
```
---
4. 默认绑定（普通函数调用）
	直接调用函数（非严格模式），`this` 指向全局对象（浏览器是 `window`，Node 是 `global`）；严格模式下为 `undefined`。
```js
function fn() { console.log(this) }
fn() // window（浏览器）或 global（Node）
```
---
5. 箭头函数（特殊规则）
	箭头函数没有自己的 `this`，它在**定义时**捕获外层作用域的 `this`，且**无法被任何方式改变**（包括 `call`、`apply`、`bind`）。
---
总结：判断顺序

> 1. 是不是 `new` 调用？ → 指向新对象
>     
> 2. 是不是箭头函数？ → 定义时外层 `this`，不能改
>     
> 3. 是不是 `call`/`apply`/`bind`？ → 指向指定对象
>     
> 4. 是不是对象方法？ → 指向该对象
>     
> 5. 都不是 → 严格模式 `undefined`，非严格模式全局对象
>
---
#### call、apply、bind 有什么区别？

	总结：
- **`call` 和 `apply`**：立即执行，区别在传参方式（逗号 vs 数组）。
- **`bind`**：不立即执行，返回新函数。

---
	`call`：立即执行，逐个传参
	**记忆口诀**：`call` —— **C** 开头，参数是 **C**omma（逗号）分隔的。
```js
function greet(greeting, punctuation) {
  console.log(greeting + ', ' + this.name + punctuation)
}

const person = { name: 'Alice' }

greet.call(person, 'Hello', '!')  // "Hello, Alice!"
```
---
	`apply`：立即执行，数组传参
	**记忆口诀**：`apply` —— **A** 开头，参数是 **A**rray（数组）。
```js
greet.apply(person, ['Hi', '.'])  // "Hi, Alice."
```

	实际场景：当参数本身就是一个数组时特别方便，比如数学函数：
```js
const nums = [5, 6, 2, 3, 7]
Math.max.apply(null, nums)  // 等价于 Math.max(5, 6, 2, 3, 7)
```
---
	`bind`：不立即执行，返回新函数
```js
const boundGreet = greet.bind(person, 'Hey')
boundGreet('!!')  // "Hey, Alice!!"
```

	实际场景：需要固定 `this` 但不立即调用的场合，比如事件回调、定时器：
---
### **异步编程：**

#### ==🔴对 Promise 的理解==

解决问题：
	在 `Promise` 出现之前，异步操作依赖**回调函数**。多个异步任务需要依次执行时，会产生层层嵌套的**回调地狱**，代码难读、难维护。

---
Promise 的三种状态：
- **`pending`**
- **`fulfilled`**
- **`rejected`**
注意：一旦从进行状态变成为其他状态就永远不能更改状态了。
---
创建Promise对象：

Promise构造函数接受一个函数作为参数，该函数的两个参数分别是`resolve`和`reject`。
```js
const promise = new Promise(function(resolve, reject) {
  // ... some code
  if (/* 异步操作成功 */){
    resolve(value);
  } else {
    reject(error);
  }
});
```

一般情况下都会使用`new Promise()`来创建promise对象，但是也可以使用`promise.resolve`和`promise.reject`这两个方法：
```js
Promise.resolve(11).then(function(value){
  console.log(value); // 打印出11
});

Promise.reject(new Error(“我错了，请原谅俺！！”));
```
---
常用方法：

|方法|作用|
|---|---|
|**`Promise.then()`**|处理成功状态|
|**`Promise.catch()`**|处理失败状态|
|**`Promise.finally()`**|无论成功/失败都执行|
|`Promise.all([...])`|等待所有 Promise 成功，一个失败则全部失败|
|`Promise.allSettled([...])`|等待所有 Promise 完成，无论成功/失败|
|`Promise.race([...])`|返回最先完成的 Promise|
|`Promise.any([...])`|返回第一个成功的 Promise|
|`Promise.resolve()`|直接返回一个成功状态的 Promise|
|`Promise.reject()`|直接返回一个失败状态的 Promise|

---
#### async/await 的原理是什么？

原理实现：
async/await是`Generator` 的语法糖。

---
async/await对Promise的优化：
- 代码读起来更加同步，优化then链
- async/await传递中间值方便
- 错误处理友好，async/await使用try/catch方便
- 调试起来也比较方便
---
捕获异常：

```js
async function fn(){
    try{
        let a = await Promise.reject('error')
    }catch(error){
        console.log(error)
    }
}
```

---
#### ==🔴宏任务和微任务的区别==

**只有异步任务才分为宏任务和微任务**

任务分类：

| 宏任务                        | 微任务                                                            |
| -------------------------- | -------------------------------------------------------------- |
| `setTimeout`、`setInterval` | promise 回调                                                     |
| DOM 事件（点击、键盘等）             | `MutationObserver`（监听 DOM 变化）                                  |
| `setImmediate`（Node.js）    | `queueMicrotask()`（一个全局函数，可以直接将一个任务放入**微任务队列**，在下一个宏任务之前立即执行。） |
| I/O 操作                     | `process.nextTick`（Node.js，优先级最高）                              |

---
#### 事件循环是怎样的？

┌───────────────────────────┐
│  执行同步代码（调用栈）                         │
│  ↓                                                            │
│  清空微任务队列                                      │  ← 微任务中产生的新微任务也会在这一轮清空
│  ↓                                                            │
│  判断是否需要渲染（如有）                     │
│  ↓                                                            │
│  从宏任务队列取出一个执行                     │  ← 每次只取一个宏任务
│  ↓                                                            │
│  回到“清空微任务队列”                             │  ← 循环往复
└───────────────────────────┘
**关键规则**：微任务队列必须**完全清空**（包括执行过程中新产生的微任务）后，才会执行下一个宏任务。

---
### **面向对象：**

#### 什么是原型？什么是原型链？

原型：

在 JavaScript 里，每个对象在创建时都会关联另一个对象，这个被关联的对象就是“原型”。使用构造函数创建一个对象时，每一个构造函数的内部都有一个 prototype 属性，它的属性值是一个对象，这个对象包含了可以由该构造函数的所有实例共享的属性和方法。

当使用构造函数新建一个对象后，在这个对象的内部将包含一个指针，指向构造函数的 prototype 属性对应的值，称为对象的原型（__proto__），这个已经是兼容性属性不推荐使用。最好用 Object.getPrototypeOf() 和 Object.setPrototypeOf() 方法替代。

---
原型链：

当访问一个对象的属性时，如果这个对象内部不存在这个属性，那么它就会去它的原型对象里找这个属性，这个原型对象又会有自己的原型，于是就这样一直找下去，也就是原型链的概念。原型链的尽头一般来说都是 Object.prototype，但最终的终点是 null。
![image.png](https://raw.githubusercontent.com/Rongon/obsidian-note/main/20260810205740875.png)

---
原型修改和重写：
```js
function Person(name) {
  this.name = name
}

// 修改原型：在原有对象上添加方法
Person.prototype.sayHi = function() {
  console.log('Hi, I am ' + this.name)
}

// 修改已有方法
Person.prototype.sayHi = function() {
  console.log('Hello, I am ' + this.name)
}

const p1 = new Person('Alice')
p1.sayHi()  // 'Hello, I am Alice'
```

```js
function Person(name) {
  this.name = name
}

const p1 = new Person('Alice')

// 重写原型：整个换成新对象
Person.prototype = {
  sayHi() { console.log('Hi, I am ' + this.name) },
  sayBye() { console.log('Goodbye') }
}

// p1 是在重写前创建的，仍然指向旧原型，无法访问新方法
// p1.sayHi()  // ❌ TypeError: p1.sayHi is not a function

// 重写后创建的实例，指向新原型
const p2 = new Person('Bob')
p2.sayHi()  // ✅ 'Hi, I am Bob'

// constructor 丢失了
console.log(Person.prototype.constructor === Person)  // false
console.log(Person.prototype.constructor === Object)  // true

// 正确的重写方式：手动补回 constructor
Person.prototype = {
  constructor: Person,  // 手动指回
  sayHi() { console.log('Hi, I am ' + this.name) }
}
```

---
原型链指向：
```js
p.__proto__  // Person.prototype
Person.prototype.__proto__  // Object.prototype
p.__proto__.__proto__ //Object.prototype
p.__proto__.constructor.prototype.__proto__ // Object.prototype
p1.__proto__.constructor // Person
Person.prototype.constructor  // Person
```

---
#### ==🔴JavaScript 如何实现继承？（5种）==

- **核心目标**：所有方法都是为了**让属性能独立（不共享）**，同时让**方法能复用（共享在原型上）**。
- **最终答案**：`组合式继承` 是经典方案，`寄生组合式继承` 是最优方案，而 `class/extends` 就是它们的**语法糖**。
---
1. 原型链继承（最原始）
	**思路**：把父类的实例作为子类的原型。
```js
function Parent() {
  this.name = 'Parent'
  this.colors = ['red', 'blue']
}

function Child() {}

Child.prototype = new Parent()  // 关键：子类原型指向父类实例

const c1 = new Child()
const c2 = new Child()
c1.colors.push('green')
console.log(c2.colors)  // ['red', 'blue', 'green'] —— 出问题了！
```

**缺点**：
- 所有子类实例**共享**父类的引用类型属性（如数组），一个改了，其他都受影响。
- 创建子类实例时，**无法向父类构造函数传参**。

2. 构造函数继承（借用父类构造函数）
	**思路**：在子类构造函数中，用 `call` 调用父类构造函数，把父类属性复制一份到子类实例上。
```js
function Parent(name) {
  this.name = name
  this.sayName = function() {  // 方法在构造函数里
    console.log(this.name)
  }
}

function Child(name) {
  Parent.call(this, name)  // 把 Parent 里的代码执行一遍
}

const c1 = new Child('Alice')
const c2 = new Child('Bob')

// 每次 new Child 都创建了新的 sayName
console.log(c1.sayName === c2.sayName)  // false
```

**解决了**：引用类型共享问题 + 可以向父类传参。
**缺点**：方法必须定义在构造函数里，每个实例都会创建一份方法的副本，**不能共享方法**，无法复用。

3. 组合继承（原型链 + 构造函数，最经典）
	**思路**：属性用构造函数继承（保证每个实例独立），方法用原型链继承（方法共享）。
```js
function Parent(name) {
  this.name = name
  this.colors = ['red', 'blue']
}

Parent.prototype.sayName = function() {
  console.log(this.name)
}

function Child(name, age) {
  // ★ 第二次调用 Parent：给子类实例添加 name 和 colors 属性
  Parent.call(this, name)
  this.age = age
}

// ★ 第一次调用 Parent：给子类原型添加 name 和 colors 属性（多余的！）
Child.prototype = new Parent()
Child.prototype.constructor = Child

const c1 = new Child('Alice', 18)

// 实例自身有 name 和 colors（来自第二次调用 Parent）
console.log(c1.name)   // 'Alice'
console.log(c1.colors) // ['red', 'blue']

// ❌ 子类原型上也有 name 和 colors（来自第一次调用 Parent），完全是多余的
console.log(Child.prototype.name)   // undefined —— 多余的属性
console.log(Child.prototype.colors) // ['red', 'blue'] —— 多余的属性

// 实例自身的属性遮盖了原型上的同名属性
// c1.name 访问的是实例自身的 'Alice'，而不是原型上的 undefined
// c1.colors 访问的是实例自身的 ['red', 'blue']，而不是原型上的 ['red', 'blue']

// 验证：用 hasOwnProperty 区分自身属性和原型属性
console.log(c1.hasOwnProperty('name'))   // true —— 自身属性
console.log(c1.hasOwnProperty('colors')) // true —— 自身属性
// 原型上的 name 和 colors 被实例属性遮盖，根本用不到，却白白占着内存
```

**优点**：属性独立 + 方法共享，是 ES6 之前最常用的继承方式。
**缺点**：父类构造函数被调用了**两次**，子类原型上多了一份多余的父类实例属性。

4. 寄生组合式继承（最优解）
	**思路**：用一个空函数作为中介，只继承父类的原型方法，不调用父类构造函数创建多余属性。
```js
function Parent(name) {
  this.name = name
  this.colors = ['red', 'blue']
}

Parent.prototype.sayName = function() {
  console.log(this.name)
}

function Child(name, age) {
  Parent.call(this, name)  // 只调用一次 Parent
  this.age = age
}

// 关键：用 Object.create 直接继承父类原型
Child.prototype = Object.create(Parent.prototype)
Child.prototype.constructor = Child

const c1 = new Child('Alice', 18)
c1.sayName()  // 'Alice'
```

**优点**：父类构造函数只调用一次，原型链上不产生多余属性，是 ES6 之前最完美的继承方式。

5. ES6 class 继承（现代标准写法）
	**思路**：用 `class` 和 `extends` 关键字，本质上是寄生组合式继承的语法糖。
```js
class Parent {
  constructor(name) {
    this.name = name
    this.colors = ['red', 'blue']
  }
  
  sayName() {
    console.log(this.name)
  }
}

class Child extends Parent {
  constructor(name, age) {
    super(name)  // 必须调用 super，相当于 Parent.call(this, name)
    this.age = age
  }
}

const c1 = new Child('Alice', 18)
c1.sayName()  // 'Alice'
```

**关键点**：
- `extends`：建立原型链。
- `super()`：在子类构造函数中必须先调用，它指向父类的构造函数。
- `sayName` 这类方法会自动挂载到父类原型上，子类实例通过原型链访问。

---
#### `ES6 的 class 和 ES5 的构造函数有什么区别？`

ES6 的 `class` 本质上是 ES5 构造函数写法的语法糖，它让代码更清晰、更安全，但底层原理仍然是原型链继承。

两者的主要区别在于：`class` 语法更简洁优雅；`class` 内部定义的方法自动不可枚举；`class` 内部自动启用严格模式，并且不存在变量提升；`class` 强制必须用 `new` 调用，避免了构造函数在 ES5 中可能被直接调用导致的 `this` 指向问题。

在继承方面，`class` 通过 `extends` 和 `super()` 关键字，用更直观的方式实现了 ES5 中复杂的寄生组合式继承，开发者不再需要手动处理原型链和构造函数指向。需要注意的是，`class` 虽然看起来像传统面向对象语言，但它本质上还是基于 JavaScript 原型的继承模型。

---
### **其他：**

#### 如何实现深拷贝？
1. `JSON.parse`+ `JSON.stringify`（最简单）
	**适用场景**：仅适用于纯数据对象（只有基本类型、普通对象和数组），且没有特殊类型和循环引用的简单场景。

```js
const obj = { a: 1, b: { c: 2 } }
const clone = JSON.parse(JSON.stringify(obj))
```

**优点**：一行代码搞定，简单快捷。
**缺点**：
- **无法处理函数**：函数会被直接丢弃，`clone` 里不会有这个方法。
    
- **无法处理 `undefined`**：值为 `undefined` 的属性会被直接删除。
    
- **无法处理 `Symbol`**：`Symbol` 类型的键值对会被忽略。
    
- **无法处理循环引用**：对象里如果有属性引用了自身，会直接报错。
    
- **无法处理特殊对象**：`Date` 会变成字符串，`RegExp` 会变成空对象，`Map`、`Set`、`Blob` 等更是无法正确处理。
---
2. 手写递归深拷贝（面试使用）
```js
function deepClone(obj, map = new WeakMap()) {
  // 基本类型直接返回
  if (obj === null || typeof obj !== 'object') return obj
  
  // 处理循环引用：如果这个对象已经被拷贝过，直接返回保存的副本
  if (map.has(obj)) return map.get(obj)
  
  // 处理日期
  if (obj instanceof Date) return new Date(obj)
  
  // 处理正则
  if (obj instanceof RegExp) return new RegExp(obj)
  
  // 处理数组和对象
  const cloneObj = Array.isArray(obj) ? [] : {}
  map.set(obj, cloneObj)  // 先保存引用，再递归拷贝属性
  
  for (let key in obj) {
    if (obj.hasOwnProperty(key)) {
      cloneObj[key] = deepClone(obj[key], map)
    }
  }
  
  return cloneObj
}
```

**缺点**：
- 需要对各种数据类型做判断，逻辑相对复杂。
---
3. `structuredClone()`（现代浏览器原生）
	**适用场景**：现代浏览器环境、不需要拷贝函数和 `Symbol` 的场景。
```js
const obj = { a: 1, b: { c: 2 }, date: new Date() }
const clone = structuredClone(obj)
```

**优点**：

- 浏览器原生支持，无需手写或引用库。
- 可以正确处理 `Date`、`RegExp`、`Map`、`Set`、`ArrayBuffer`、`Blob` 等复杂类型。
- 支持循环引用，不会报错。

**缺点**：

- **无法处理函数**：函数会被直接报错（`DataCloneError`）。
- **无法处理 `Symbol`**。
- **无法处理 DOM 节点**。
- 兼容性相对较新（Chrome 98+、Node 17+），老旧浏览器不支持。
---
4. Lodash `cloneDeep`（第三方库）
```js
import { cloneDeep } from 'lodash-es'

const obj = { a: 1, b: { c: 2 }, fn: () => {} }
const clone = cloneDeep(obj)
```

**优点**：经过大量项目验证，处理了几乎所有边界情况，是最可靠的方案。
**缺点**：需要引入额外的库，增加项目体积。
**适用场景**：项目中已经使用了 Lodash，或者需要处理极其复杂的对象结构时。

---

#### 什么是防抖和节流？如何实现？

防抖和节流是前端性能优化中用于**控制函数执行频率**的两种常用手段，主要用于处理高频触发的事件，如 `scroll`、`resize`、`input`、`mousemove` 等。

---
防抖：

**概念**：在事件被连续触发时，防抖会不断重置计时器，只有当用户停止触发一段时间后，函数才会执行一次。可以理解为“等你不动了再干”。

**适用场景**：
- 输入框实时搜索（等待用户输入完再发请求）
- 窗口大小 `resize` 回调
- 按钮提交防重复点击

**基本实现**：
```js
function debounce(fn, delay) {
  let timer = null                          // ① 闭包变量：保存定时器 ID

  return function (...args) {               // ② 返回新函数（闭包）
    clearTimeout(timer)                     // ③ 每次触发，清除上次的定时器
    timer = setTimeout(() => {              // ④ 重新设置定时器
      fn.apply(this, args)                  // ⑤ 延迟结束后执行原函数
    }, delay)
  }
}

const handleInput = debounce((e) => {
  console.log('搜索:', e.target.value);
}, 300);
input.addEventListener('input', handleInput);
```

**带立即执行选项的实现**（有时需要第一次触发时立即执行，后续防抖）：
```js
function debounce(fn, delay, immediate = false) {
  let timer = null                          // ① 闭包变量：保存定时器 ID

  return function (...args) {               // ② 返回新函数（闭包）
    const callNow = immediate && !timer     // ③ 判断是否立即执行

    clearTimeout(timer)                     // ④ 清除上次定时器

    timer = setTimeout(() => {              // ⑤ 设置新定时器
      timer = null                          // ⑥ 定时器到期：清空标记
      if (!immediate) fn.apply(this, args)  // ⑦ 非立即模式下，到期后执行
    }, delay)

    if (callNow) fn.apply(this, args)       // ⑧ 立即模式且首次触发，立刻执行
  }
}
```
---
节流：
**概念**：无论事件触发有多频繁，节流会保证在固定的时间间隔内最多执行一次函数。可以理解为“到点了就干一次”。

**适用场景**：
- 滚动加载更多（`scroll`）
- 鼠标移动事件（`mousemove`）
- 页面元素拖拽

**基本实现（时间戳版）**：
```js
function throttle(fn, delay) {
  let lastTime = 0                          // ① 记录上次执行的时间戳

  return function (...args) {               // ② 返回新函数（闭包）
    const now = Date.now()                  // ③ 获取当前时间戳

    if (now - lastTime >= delay) {          // ④ 判断是否超过间隔
      fn.apply(this, args)                  // ⑤ 执行原函数
      lastTime = now                        // ⑥ 更新最后执行时间
    }
  }
}

const handleScroll = throttle(() => {
  console.log('滚动位置:', window.scrollY);
}, 200);
window.addEventListener('scroll', handleScroll);
```

**定时器版**：
```js
function throttle(fn, delay) {
  let timer = null                          // ① 闭包变量：保存定时器 ID

  return function (...args) {               // ② 返回新函数（闭包）
    if (timer) return                       // ③ 如果已有等待中的任务，直接忽略本次触发

    timer = setTimeout(() => {              // ④ 设置定时器
      fn.apply(this, args)                  // ⑤ 延迟后执行原函数
      timer = null                          // ⑥ 清空标记，允许下次触发
    }, delay)
  }
}
```

**记忆口诀**：防抖是“等你不动”，节流是“到点就动”。

---
#### 什么是事件委托？

事件委托本质上是利用了**浏览器事件冒泡**的机制。

应用场景：
- **无限滚动列表**：对列表容器进行委托，处理每个列表项的点击事件。
    
- **动态表格操作**：表格的行经常增删，在`<tbody>`上委托“编辑”、“删除”等按钮事件。
    
- **全局事件监听**：在 `document` 或 `document.body` 上委托事件，以达到全局统一管理的目的。

优化点：
- **性能优化**：当有成百上千个子元素需要监听时，为每个子元素单独绑定事件会消耗大量内存。事件委托只需要**绑定一个事件处理器**，内存占用与子元素数量无关。
    
- **动态元素监听**：对于未来通过JavaScript动态添加的元素，直接绑定的事件不会生效。而事件委托因为监听的是父元素，所以对**任何时刻添加**的子元素都能自动响应，无需手动重新绑定。

vue示例：
```vue
<template>
  <!-- 父容器监听 click 事件，实现事件委托 -->
  <ul @click="handleClick">
    <li v-for="item in items" :key="item.id" :data-id="item.id">
      {{ item.text }}
      <button>删除</button>
    </li>
  </ul>
</template>

<script setup>
import { ref } from 'vue'

const items = ref([
  { id: 1, text: '项目 1' },
  { id: 2, text: '项目 2' },
  { id: 3, text: '项目 3' }
])

function handleClick(event) {
  // 1. 通过 event.target 获取实际被点击的元素
  const target = event.target
  
  // 2. 判断是否点击了某个特定子元素（例如 button）
  if (target.tagName === 'BUTTON') {
    // 3. 从最近的 <li> 中获取数据 id
    const li = target.closest('li')
    const id = li.dataset.id
    console.log('删除项目 ID:', id)
  }
}
</script>
```

react示例：
```jsx
import React, { useState } from 'react'

function App() {
  const [items, setItems] = useState([
    { id: 1, text: '项目 1' },
    { id: 2, text: '项目 2' },
    { id: 3, text: '项目 3' }
  ])

  // 事件委托处理函数
  const handleClick = (event) => {
    const target = event.target
    // 判断点击的是按钮
    if (target.tagName === 'BUTTON') {
      const li = target.closest('li')
      const id = li.dataset.id
      console.log('删除项目 ID:', id)
    }
  }

  return (
    <ul onClick={handleClick}>
      {items.map(item => (
        <li key={item.id} data-id={item.id}>
          {item.text}
          <button>删除</button>
        </li>
      ))}
    </ul>
  )
}

export default App
```
---

### **补充 · ES Module 和 CommonJS 有什么区别？**

|              | CommonJS（`require`）      | ES Module（`import`）        |
| ------------ | ------------------------ | -------------------------- |
| 加载时机         | 运行时，同步                   | 编译时，静态分析                   |
| 值            | 导出的是**值的拷贝**（改原变量不影响已导出） | 导出的是**引用**（活的绑定）           |
| 位置           | 可以写在 `if` 里              | 只能顶层，不能条件加载（`import()` 除外） |
| `this`       | 指向 `module.exports`      | 顶层 `this` 是 `undefined`    |
| tree shaking | 做不到（要到运行才知道用什么）          | 能做到（静态结构）                  |

工程影响：Node 现在两者都支持（`.mjs` / `type: module`）；浏览器只认 ESM；打包器能把 ESM 摇树优化，CJS 基本只能整体打包。

---
### ==🔴**补充 · 垃圾回收是怎么回事？什么情况才算内存泄漏？**==

V8 用**分代回收**：新对象进新生代（Scavenge，复制存活对象，快但频繁），活过两轮进老生代（标记-清除 + 标记-整理，慢但少跑）。判活的标准是「从 GC Roots（全局对象、调用栈上的变量、闭包环境）出发能不能找到它」，找不到就回收。

所以**内存泄漏的定义**是「对象已经没用了，但仍有活的引用链能到它」—— GC 看不到「没用」，只看「有没有引用」。前端最常见的三种：没解绑的事件监听、没清的定时器、只增不减的缓存（Map 存了 DOM 或大数组）。

排查手段：DevTools Memory 拍两次堆快照比增量、Performance monitor 看 JS heap 是否只涨不落、`querySelectorAll` 数 DOM 节点是否持续增长。

---
# ts（11）

## 经典面试题

### TypeScript 和 JavaScript 有什么区别？TypeScript 的优势是什么？

TypeScript 与 Js 核心区别在于 TypeScript 增加了**静态类型系统**，能在编译时提前发现类型错误，而不像 JavaScript 只能在运行时暴露问题。

TypeScript 的优势主要体现在：静态类型检查能提前发现错误；编辑器智能提示能显著提升开发效率；类型定义本身就是代码的最佳文档，降低团队协作和维护成本；重构时编译器会自动提示所有受影响的代码，安全可靠。

---
### ==🔴interface 和 type 有什么区别？什么时候用 interface，什么时候用 type？==

1. 定义范围不同
	`type` 可以定义 `interface` 无法表示的类型：
```ts
// type 可以定义原始类型别名
type Name = string

// type 可以定义联合类型
type Status = 'loading' | 'success' | 'error'

// type 可以定义元组
type Point = [number, number]

// type 可以定义交叉类型
type A = { a: number }
type B = { b: string }
type AB = A & B

// interface 主要定义对象形状
interface User {
  name: string
  age: number
}
```

2. 扩展方式不同
	两者都可以扩展，但 `interface` 的 `extends` 在复杂类型时更易读。
```ts
// interface 使用 extends
interface Animal { name: string }
interface Dog extends Animal { breed: string }

// type 使用交叉类型 &
type Animal = { name: string }
type Dog = Animal & { breed: string }
```

3. 声明合并（interface 独有）
	声明合并非常适合**扩展第三方库的类型**，比如给 `Window` 或 `Vue Router` 的 `RouteMeta` 添加自定义属性。
```ts
// interface 同名会自动合并
interface User {
  name: string
}
interface User {
  age: number
}
// 最终 User = { name: string; age: number }

// type 重复定义会报错
type User = { name: string }
type User = { age: number }  // ❌ 错误：标识符 "User" 重复
```

4. 映射类型与高级类型（type 更强）
```ts
// type 可以使用映射类型
type Readonly<T> = {
  readonly [P in keyof T]: T[P]
}

// type 可以使用条件类型
type IsString<T> = T extends string ? true : false

// interface 不能直接实现这些
```
---
优先使用 `interface` 的场景：

- **定义对象/类/函数的形状**（最常用）
- **需要被继承或实现**（`extends`、`implements`）
- **需要声明合并**（如扩展第三方库的类型）
```js
interface User {
  name: string
  age: number
}

interface Admin extends User {
  role: string
}

class Person implements User {
  name = 'Alice'
  age = 30
}
```

必须使用 `type` 的场景：

- **定义原始类型别名**（`type Name = string`）
- **定义联合类型**（`type Status = 'loading' | 'success'`）
- **定义元组**（`type Point = [number, number]`）
- **使用映射类型、条件类型等高级类型**
- **需要交叉类型组合多个类型**
```ts
type Status = 'loading' | 'success' | 'error'
type Point = [number, number]
type PartialUser = Partial<User>
```

**哲学理念的分离：契约 vs 别名**

TypeScript 的设计受到了两种不同编程范式的影响：

- `interface` 代表**面向对象**的思维。它在声明一个“契约”，告诉外界“这个对象长什么样，并且以后可能还会扩张”。

- `type` 代表**函数式**思维。它在声明一个“别名”，告诉编译器“这只是一段类型的快捷方式或数学计算”。

微软的 TS 团队认为，保持这两个关键字的独立，能强迫开发者在写代码时思考：**我到底是在定义一个可扩展的实体，还是在做复杂的类型运算？** 这种语义上的分离，让代码阅读起来更清晰。

---
### any、unknown、never 三种类型有什么区别？

- `any`：最宽松，放弃检查

**特点**：相当于告诉 TypeScript“这个变量你别管了”，完全跳过类型检查。

**使用场景**：
- 快速原型、紧急修复
- 渐进式迁移旧 JS 项目

**风险**：**完全失去类型保护**，错误只能在运行时暴露。

---
- `unknown`：未知但安全

**特点**：表示“我现在不知道它是什么类型”，必须先**类型收窄**后才能使用。

**使用场景**：
- API 返回值不确定结构时
- 处理 `JSON.parse()` 的结果
- `catch` 捕获的错误（默认 `unknown`）
- 任何“我不确定类型但想保持安全”的场景

**优势**：**安全**，强制你在使用前确认类型，避免运行时错误。

```ts
// 假设这是从后端 API 或 JSON.parse() 获取的数据，我们不知道具体结构
function processApiData(data: unknown) {
  // ❌ 错误：如果是 unknown，不能直接调用任何属性或方法
  // console.log(data.length); 

  // ✅ 正确：必须先进行类型收窄（Type Narrowing）
  if (typeof data === 'string') {
    // 在这个 if 分支里，TS 已经确认 data 是 string
    console.log('字符串长度：', data.length); 
  } else if (Array.isArray(data)) {
    // 在这个分支里，TS 确认 data 是数组
    console.log('数组元素个数：', data.length);
  } else {
    console.log('未知的数据类型');
  }
}
```

---
- `never`：不可能存在的类型

**特点**：表示“永远不会有值”。是所有类型的**子类型**，但没有任何类型可以赋给它。

**使用场景**：
- 函数永远不会返回（抛错、死循环）
- 穷尽性检查（确保覆盖所有联合类型分支）
- 作为其他类型的子类型，可用于类型运算

```ts
// 这个函数只要调用，就一定会抛出异常，永远不可能执行到 return
function throwError(msg: string): never {
  throw new Error(msg);
}
```

```ts
// **穷尽性检查（最经典的应用场景）**
type Shape = 'circle' | 'square';

function getArea(shape: Shape): number {
  switch (shape) {
    case 'circle':
      return 3.14 * 10 * 10;
    case 'square':
      return 10 * 10;
    default:
      // 假设未来某天，有人给 Shape 加了一个新类型 'triangle'
      // 此时，走到 default 分支的 shape 就会变成 'triangle' 类型
      // 而 assertNever 要求参数必须是 never，所以 TS 会立刻报错，提醒你漏写了逻辑！
      return assertNever(shape);
  }
}

// 专门用于 exhaustive check（穷尽性检查）的函数
function assertNever(x: never): never {
  throw new Error('Unexpected shape: ' + x);
}
```
---
### ==🔴什么是泛型？如何使用泛型约束？==

总结：

泛型是 TypeScript 中一种让类型也变成“参数”的机制，允许我们在定义函数、接口、类时不指定具体类型，而在使用时再确定。这样既能保持类型安全，又能提高代码复用性。

泛型约束则是通过 `extends` 关键字来限制泛型类型的范围，比如 `T extends HasLength` 要求 `T` 必须拥有 `length` 属性。常见的约束包括指定接口、使用 `keyof` 限制为对象的键、以及用交叉类型同时满足多个约束。

---
- 泛型：
	泛型是 TypeScript 中一种**在定义时不指定具体类型，而在使用时才确定类型**的机制。它让函数、接口、类等能够适用于多种类型，同时保持类型安全。

	简单说：**泛型就是“类型的参数”。**

```ts
// 没有泛型时，只能用 any，失去类型安全
function identity(value: any): any {
  return value
}

// 使用泛型：T 是一个类型变量，调用时才确定具体类型
function identity<T>(value: T): T {
  return value
}

const s = identity('hello')   // s 的类型被推断为 string
const n = identity(42)        // n 的类型被推断为 number
```
`<T>` 就是泛型参数，`T` 是名字（可以叫任何名字，如 `U`、`Type`），它在函数调用时被具体的类型替换。

---
常用场景：
1. 函数泛型
```ts
function getFirst<T>(arr: T[]): T | undefined {
  return arr[0]
}

getFirst([1, 2, 3])       // T = number
getFirst(['a', 'b', 'c']) // T = string
```

2. 接口泛型
```ts
interface ApiResponse<T> {
  data: T
  code: number
  message: string
}

// 使用时要指定具体类型
const userResponse: ApiResponse<{ name: string }> = {
  data: { name: 'Alice' },
  code: 200,
  message: 'ok'
}
```

3. 类泛型
```ts
class Stack<T> {
  private items: T[] = []
  
  push(item: T) { this.items.push(item) }
  pop(): T | undefined { return this.items.pop() }
}

const numberStack = new Stack<number>()
numberStack.push(1)
numberStack.push(2)
```

---
- 泛型约束：
	默认情况下，泛型变量 `T` 可以是任何类型。但有时候我们希望限制它必须具备某些属性或方法，这时就需要**泛型约束**。

	使用 `extends` 关键字来约束泛型类型。

1. 基本约束
```ts
// 约束 T 必须包含 length 属性
function getLength<T extends { length: number }>(value: T): number {
  return value.length
}

getLength('hello')        // ✅ string 有 length
getLength([1, 2, 3])      // ✅ array 有 length
getLength(42)             // ❌ number 没有 length，编译报错
```

2. 使用接口定义约束
```ts
interface HasLength {
  length: number
}

function logLength<T extends HasLength>(value: T): void {
  console.log(value.length)
}
```

3. 使用 keyof 约束泛型参数为对象的键
	这里 `K extends keyof T` 表示 `K` 必须是 `T` 类型的键名之一。
```ts
function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key]
}

const person = { name: 'Alice', age: 30 }
getProperty(person, 'name')  // ✅ 返回 string
getProperty(person, 'age')   // ✅ 返回 number
getProperty(person, 'email') // ❌ 'email' 不是 person 的键，编译报错
```

4. 多个约束（交叉类型）
```ts
interface HasId {
  id: number
}
interface HasName {
  name: string
}

// T 必须同时满足 HasId 和 HasName
function process<T extends HasId & HasName>(item: T): void {
  console.log(item.id, item.name)
}
```
---
### ==🔴TypeScript 的工具类型 Partial、Pick、Omit 是如何实现的？==

总结：

这三个工具类型都是通过**映射类型**实现的。

`Partial<T>` 的定义是 `{ [P in keyof T]?: T[P] }`，它遍历 `T` 的所有属性，然后把每个属性都变成可选属性。

`Pick<T, K>` 的定义是 `{ [P in K]: T[P] }`，其中 `K extends keyof T`，它从 `T` 中挑选出 `K` 指定的那些属性来构造新类型。

`Omit<T, K>` 则是 `Pick<T, Exclude<keyof T, K>>`，它先用 `Exclude` 从 `T` 的所有键中排除 `K` 包含的键，再用 `Pick` 选出剩余的键。它的作用是从类型中删除某些属性。

---
1. `Partial<T>`：让所有属性变为可选
```ts
interface User {
  name: string
  age: number
}

type PartialUser = Partial<User>
// 结果：{ name?: string; age?: number }
```
---
2. `Pick<T, K>`：从类型中挑选部分属性构造新类型
```ts
interface User {
  name: string
  age: number
  email: string
}

type UserPreview = Pick<User, 'name' | 'email'>
// 结果：{ name: string; email: string }
```
---
3. `Omit<T, K>`：从类型中排除部分属性构造新类型
```ts
interface User {
  name: string
  age: number
  email: string
}

type UserWithoutEmail = Omit<User, 'email'>
// 结果：{ name: string; age: number }
```
---
### 如何在 Vue/React 项目中使用 TypeScript？

vue：
1. 定义 Props 和 Emits（类型声明）
```vue
<script setup lang="ts">
// 1. 定义 Props 接口
interface Props {
  title: string;
  count?: number; // 可选属性
}

// 使用 withDefaults 提供默认值
const props = withDefaults(defineProps<Props>(), {
  count: 0
});

// 2. 定义 Emits 事件签名
const emit = defineEmits<{
  (e: 'update', id: number): void;
  (e: 'delete', id: number): void;
}>();

const handleClick = () => {
  emit('update', 123); // 编辑器会检查参数必须是 number
};
</script>
```

2. 状态与计算属性的类型推导
	`ref` 和 `computed` 通常会自动推导，复杂类型建议显式指定。
```vue
<script setup lang="ts">
import { ref, reactive, computed } from 'vue';

interface User {
  name: string;
  age: number;
}

// 自动推导为 Ref<number>
const count = ref(0); 

// 复杂对象建议显式泛型
const user = reactive<User>({ name: 'Alice', age: 25 });

// computed 自动推导为 ComputedRef<string>
const greeting = computed(() => `Hello, ${user.name}`);
</script>
```

3. 模板 Ref（获取 DOM 或组件实例）
```vue
<script setup lang="ts">
import { ref, onMounted } from 'vue';

// 声明为 HTMLInputElement 或 null
const inputRef = ref<HTMLInputElement | null>(null);

onMounted(() => {
  // 需要可选链，因为可能是 null
  inputRef.value?.focus(); 
});
</script>

<template>
  <input ref="inputRef" />
</template>
```
---
React：
1. 定义 Props（使用 Interface 或 Type）
```ts
import React from 'react';

interface ButtonProps {
  label: string;
  disabled?: boolean;
  onClick: (id: number) => void;
}

// 推荐：直接给解构参数加上 ButtonProps 类型
const MyButton = ({ label, disabled = false, onClick }: ButtonProps) => {
  return (
    <button disabled={disabled} onClick={() => onClick(1)}>
      {label}
    </button>
  );
};

export default MyButton;
```

2. Hooks 的类型指定
	`useState` 大多数情况能自动推导，但初始值为 `null` 或复杂对象时需要显式指定。
```ts
import { useState, useRef, useEffect } from 'react';

// 自动推导为 number
const [count, setCount] = useState(0);

// 指定为 User 或 null
interface User { name: string }
const [user, setUser] = useState<User | null>(null);

// useRef 获取 DOM 节点
const inputRef = useRef<HTMLInputElement>(null);

useEffect(() => {
  inputRef.current?.focus();
}, []);
```

3. 事件处理函数类型
	React 有一整套事件类型（`React.ChangeEvent`、`React.MouseEvent` 等）。
```ts
// 输入框变化事件
const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
  console.log(e.target.value);
};

// 按钮点击事件
const handleClick = (e: React.MouseEvent<HTMLButtonElement>) => {
  e.preventDefault();
};
```
---
通用最佳实践：

1. **API 响应泛型化**：封装 Axios/Fetch 时，使用泛型定义返回值类型，让业务层直接拿到有提示的数据。
```ts
interface ApiResponse<T> {
  code: number;
  data: T;
  message: string;
}
// 使用时：ApiResponse<User>
```

2. **类型文件抽离**：把全局共享的类型（如 `User`、`Order`）放到 `src/types/` 目录下，通过 `import type` 导入，避免打包冗余。

3. **巧用工具类型**：对于组件的 Props 或 API 返回值，善用 `Partial<T>`（全变可选）、`Pick<T, K>`（挑属性）、`Omit<T, K>`（去属性）来减少重复代码。

---
### tsconfig.json 中的 strict 选项包含哪些子选项？

`tsconfig.json` 中的 `"strict": true` 是一个复合选项，开启后相当于同时启用以下 7 个严格检查选项：

1. `noImplicitAny`

- **作用**：禁止隐式 `any` 类型。
    
- **表现**：函数参数、变量等如果没有显式标注类型，且无法被推断时，会直接报错。
    
- **示例**：`function foo(param) {}` 会报错，必须写成 `function foo(param: string) {}`。
---
2. `noImplicitThis`

- **作用**：禁止 `this` 隐式 `any` 类型。
    
- **表现**：在函数或类方法中使用 `this` 时，如果上下文无法推断出 `this` 的类型，会报错。
---
3. `alwaysStrict`

- **作用**：始终以严格模式解析代码，并在生成的 JavaScript 文件顶部添加 `"use strict"`。
    
- **表现**：启用后，代码将遵循 ES5 严格模式的规则。
---
4. `strictBindCallApply`

- **作用**：对 `bind`、`call`、`apply` 的参数类型进行严格检查。
    
- **表现**：调用这些方法时，传入的参数必须与目标函数签名匹配，否则报错。
---
5. `strictNullChecks`

- **作用**：将 `null` 和 `undefined` 视为独立的类型，不再允许它们赋给其他类型（如 `string`、`number`）。
    
- **表现**：除非使用联合类型（如 `string | null`），否则 `null`/`undefined` 不能赋值。这是最重要的严格检查之一。
---
6. `strictFunctionTypes`

- **作用**：对函数参数类型进行**逆变**检查。
    
- **表现**：在类型系统中，函数参数类型必须满足严格的子类型关系，防止不安全的函数赋值。
---
7. `strictPropertyInitialization`

- **作用**：要求类的属性必须在构造函数中初始化，或者使用 `!` 断言明确表示不初始化。
    
- **表现**：如果属性未在声明时或构造函数中赋值，且未标记为可选或 `!`，会报错。⚠️ 该选项需要同时开启 `strictNullChecks` 才能生效。
---
补充说明：
- 在 `tsconfig.json` 中，如果你只想开启部分严格检查，可以单独设置这些选项，而不使用 `"strict": true`。
---
### ==🔴如何为第三方 JavaScript 库编写类型声明文件？==

总结：

为第三方 JavaScript 库编写类型声明文件，通常就是创建一个 `.d.ts` 文件，使用 `declare module '库名'` 来声明模块，然后在内部用 `export` 描述该库的 API，比如导出函数、接口、类、常量等。需要根据库的模块格式选择 `export default` 还是 `export =`。然后把文件放到项目的 `types` 目录，并确保被 `tsconfig.json` 包含。

如果是全局库，可以用 `declare global` 扩展全局对象。如果只是想快速解决报错，写一个简写声明 `declare module '库名';` 就行，但会丢失类型安全。

实际开发中，优先检查是否有 `@types` 包，如果没有再手写。手写时要尽量精确描述 API，可以用函数重载、接口合并等特性，让类型提示更好用。

---
核心步骤：

1. 创建一个 `.d.ts` 文件

	通常放在项目的 `types/` 或 `src/types/` 目录下，并确保该目录被 `tsconfig.json` 的 `include` 包含。

---
2. 使用 `declare module` 声明模块

	对于 npm 包，使用模块声明来覆盖整个库。
```ts
// types/my-library.d.ts
declare module 'my-library' {
  // 在这里描述库的 API
}
```
---
3. 在模块内部描述类型

	根据库的实际 API，使用 `export` 声明函数、接口、类、常量等。
```ts
declare module 'my-library' {
  export interface Options {
    retry?: number
    timeout?: number
  }

  export function createClient(options: Options): Client

  export class Client {
    get(url: string): Promise<any>
    post(url: string, data: any): Promise<any>
  }

  export const version: string
}
```
---
4. 处理默认导出和 CommonJS 导出

- **ES Module 默认导出**：
```ts
declare module 'my-library' {
  export default function main(param: string): void
}
```

- **CommonJS 模块（`module.exports = ...`）**：
```ts
declare module 'my-library' {
  function main(param: string): void
  export = main
}
```

- **同时有具名和默认导出**：
```ts
declare module 'my-library' {
  export default function main(param: string): void
  export function helper(): void
}
```

---
5. 处理命名空间（全局库）

	如果库暴露为一个全局变量（如 jQuery 的 `$`），使用 `declare global` 或全局声明：
```ts
declare global {
  interface Window {
    myGlobalLibrary: any
  }
}

// 或者直接声明全局变量
declare var myGlobalLibrary: any
```
---
6. 快速声明（所有类型为 `any`）

	如果只是想快速让项目不报错，可以写一个简写声明：
```ts
declare module 'my-library'
```

这样库的所有导出都是 `any`，失去了类型安全，但暂时可用。

---
示例：为 `lodash` 的一部分编写声明

假设有一个简单的库 `math-utils`，源码可能是这样：
```ts
// math-utils.js
export function add(a, b) {
  return a + b
}

export function multiply(a, b) {
  return a * b
}

export const PI = 3.14159

export default function sum(numbers) {
  return numbers.reduce((a, b) => a + b, 0)
}
```

对应的声明文件：
```ts
// types/math-utils.d.ts
declare module 'math-utils' {
  export function add(a: number, b: number): number
  export function multiply(a: number, b: number): number
  export const PI: number

  export default function sum(numbers: number[]): number
}
```
---
如何让 TypeScript 找到声明文件：

1. **直接放在项目源码中**：确保 `.d.ts` 文件在 `tsconfig.json` 的 `include` 范围内（如 `src/**/*.d.ts`）。
    
2. **使用 `typeRoots` 指定目录**：在 `tsconfig.json` 中设置 `typeRoots`，然后在该目录下为每个库建一个文件夹。
    
3. **安装 `@types` 包**：很多库已经有社区维护的类型，直接 `npm install -D @types/xxx`。
    
4. **发布到 DefinitelyTyped**：如果是为开源社区做贡献，可以将声明文件提交到 DefinitelyTyped 仓库。
---
最佳实践和注意事项：

- **准确描述 API**：了解库的实际参数和返回值，避免用 `any` 滥用。
    
- **支持声明合并**：如果需要扩展第三方库已有的类型，使用 `interface` 而不是 `type`，因为接口可以合并。
    
- **处理重载**：如果函数有多个签名，使用函数重载。
    
- **测试声明文件**：写一个 `test.ts` 文件，导入库并使用，运行 `tsc --noEmit` 查看是否报错。
    
- **逐步完善**：可以先用简写 `any`，再逐步补全类型。
---

### ==🔴**补充 · 类型收窄（narrowing）有哪些手段？**==

- `typeof x === 'string'`、`Array.isArray(x)`、`x instanceof Date`。
```ts
function processValue(val: string | number) {
  if (typeof val === 'string') {
    // 这里 TS 知道 val 一定是 string
    console.log(val.toUpperCase());
  } else {
    // 这里 TS 知道 val 一定是 number
    console.log(val.toFixed(2));
  }
}
```

- `'a' in x`：按属性存在收窄。
	用于通过判断某个属性是否存在，来区分两个结构不同的对象联合类型。
```ts
interface Admin { name: string; permissions: string[] }
interface NormalUser { name: string; email: string }

function checkUser(user: Admin | NormalUser) {
  if ('permissions' in user) {
    // 这里 TS 知道 user 是 Admin
    console.log(user.permissions);
  } else {
    // 这里 TS 知道 user 是 NormalUser
    console.log(user.email);
  }
}
```

- **判别联合**：`if (x.kind === 'ok')` —— 最常用，靠公共字段收窄整个联合类型。
	最强大、最常用的模式。联合类型中每个接口都有一个**公共的字面量字段**（比如 `type` 或 `status`）。
```ts
type Response = 
  | { status: 'success'; data: string[] }
  | { status: 'error'; message: string };

function handleResponse(res: Response) {
  if (res.status === 'success') {
    // TS 知道这里是成功分支，自动推断出 res 有 data 属性
    console.log(res.data);
  } else {
    // TS 知道这里是失败分支，自动推断出 res 有 message 属性
    console.error(res.message);
  }
}
```

- 自定义类型守卫：`function isUser(x: unknown): x is User`。
	当上述内置方法不够用，或者你想复用判断逻辑时，可以用 `arg is Type` 语法自定义一个函数。
```ts
interface User { id: number; name: string }

// 返回值类型写为 `user is User`
function isUser(user: unknown): user is User {
  return (
    typeof user === 'object' && 
    user !== null && 
    'id' in user && 
    'name' in user
  );
}

function printUser(data: unknown) {
  if (isUser(data)) {
    // 一旦通过判断，这里 TS 就确信 data 是 User 类型
    console.log(data.name);
  }
}
```

- 断言函数：`function assertUser(x: unknown): asserts x is User`。
	如果检查不通过就直接抛出错误中断执行，可以用 `asserts` 语法。常用于在函数开头校验参数。
```ts
// 返回值类型写为 `asserts val is string`
function assertIsString(val: unknown): asserts val is string {
  if (typeof val !== 'string') {
    throw new Error('Not a string!');
  }
}

function doSomething(val: unknown) {
  assertIsString(val);
  // 执行完上面这行断言后，TS 会认为下面的 val 100% 是 string
  console.log(val.toUpperCase());
}
```

- 空值收窄：`x != null` 能同时摘掉 `null` 和 `undefined`。
	`!= null` 是一个非常巧妙的写法，它不仅能判断 `null`，**同时也能排除 `undefined`**（因为 `null == undefined`）。
```ts
function printLength(str: string | null | undefined) {
  if (str != null) {
    // 这里 TS 知道 str 既不是 null 也不是 undefined，一定是 string
    console.log(str.length);
  }
}
```

追问「`as` 算不算收窄」：不算。`as` 是骗编译器，运行时不校验；收窄是编译器自己推出来的结论。

---
### ==🔴**补充 · `satisfies` 是干什么的？和类型标注有什么区别？**==

`satisfies` 用来**校验形状但不改写推断结果**。

我们用一个**定义主题色配置**的场景来对比。在这个场景里，我们既希望约束“所有的键和值必须是字符串”，又希望保留具体的颜色值（以便 IDE 能精准提示或做类型判断）。

1. 使用类型标注 `: Record<string, string>`
```ts
// 强制标注类型：Record<string, string>
const theme1: Record<string, string> = {
  primary: '#1890ff',
  success: '#52c41a',
};

// ✅ 形状校验通过：键和值都是 string
// ❌ 但类型信息被“放宽”了，丢失了具体的字面量
type PrimaryColor = typeof theme1.primary; 
// PrimaryColor 的类型是 string（而不是 '#1890ff'）

// 所以如果你手滑拼错了属性，TS 不会报错
console.log(theme1.prmiary); // 编译通过，运行时报错（undefined）
```

2. 使用 `satisfies` 操作符
```ts
// 使用 satisfies 校验：必须满足 Record<string, string>
const theme2 = {
  primary: '#1890ff',
  success: '#52c41a',
} satisfies Record<string, string>;

// ✅ 形状校验通过
// ✅ 类型信息完美保留！
type PrimaryColor2 = typeof theme2.primary; 
// PrimaryColor2 的类型是 '#1890ff'（精确的字面量类型）

// 此时，如果你在代码里写错了属性名，TS 依然会精准报错
// console.log(theme2.prmiary); // ❌ 编译报错：属性 'prmiary' 不存在
```

什么时候适合用 `satisfies`？

当你想**校验一个对象是否符合某个形状，但你又极其需要保留它原本精准的字面量类型**时。如复杂的配置对象（配置表、路由表、主题 Token）。这就是 `satisfies` 的核心主场。如果你用 `:` 标注，键值的字面量信息全丢了，你的代码提示和自动补全就废了。

---
### **补充 · 为什么更推荐联合类型而不是 `enum`？**

随着前端工程化的发展，大家逐渐发现了 `enum` 的致命缺陷，**联合类型（Union Types）几乎全面胜出**：

- **零运行时开销（最关键）**：联合类型 `type Status = 'active' | 'disabled'` 在编译后**完全消失**，不产生任何代码。而 `enum` 会编译出一个巨大的 IIFE（立即执行函数）对象。在现代前端极其看重打包体积（Tree-shaking）的今天，这是原罪。

- **与 JSON / 后端交互更自然**：前后端交互的数据是 JSON。如果你用字符串联合类型 `'active'`，网络请求里传的就是 `"active"`。但如果你用数字枚举，传过去就是个 `1`，如果不查代码根本不知道 `1` 代表什么。

- **避免“反向映射”的污染**：数字枚举会把对象变成双向映射（`{ 0: 'Up', Up: 0 }`），如果你用 `Object.keys(Direction)`，会得到 `['0', '1', 'Up', 'Down']`，这在某些场景下会导致灾难性的 Bug。

- **`const enum` 的坑**：为了解决体积问题，TS 推出了 `const enum`，但它遇到 Babel 或 Vite 的 `isolatedModules` 模式时会报错（因为它需要跨文件编译才能把值内联），非常折腾。

```ts
type Status = 'active' | 'disabled'
function assertNever(x: never): never { throw new Error(String(x)) }
```

补一句：团队已经在用 `enum` 就别为风格重构，成本不划算。

---
# vue（20）
## 经典面试题

### **基础概念：**

#### ==🔴Vue 有什么特点？==

Vue 最大的特点是**渐进式**。它不像 React 那样需要一个完整的生态才能发挥作用，可以只用一个 script 标签引入 Vue 做一个小交互，也可以用它配合 Router、Pinia、Vite 构建大型应用。

第二点是**响应式系统**。Vue 的响应式是自动依赖追踪的，只需要声明数据，模板里用到这个数据的地方会自动更新，不需要像 React 那样手动优化或用 memo。

🧠 底层原理到底有什么不一样？

1. **Vue 的“自动依赖追踪”**：  
    Vue 靠的是底层的 `Proxy`。当组件渲染时，模板里读取了 `count`，Vue 就会把“这个组件/这个 DOM”记录到 `count` 的“订阅名单”里。数据一变，Vue 就精准去通知名单里的人。**颗粒度极细。**

2. **React 的“函数式思维”**：  
    React 的哲学是 `UI = f(state)`**（视图是状态的函数）**。只要 `state` 变了，React 就会重新调用 `f`（也就是组件函数），算出新的 UI。React 本身**不追踪数据被谁用了**，它只知道“数据变了，我要把当前组件树重新跑一遍比对（Diff）”。
---
第三点是**开发体验**。Vue 的单文件组件把模板、逻辑、样式放在一起，结构清晰；模板语法接近 HTML，学习成本低，团队协作时上手快。

我个人在项目中感受最深的是它的响应式和易用性，让我能更专注业务逻辑，而不用过多关心底层渲染。

---
#### ==🔴MVVM 模式是什么？==

总结：
MVVM 是一种前端架构模式，分为 Model（数据）、View（视图）、ViewModel（视图模型）三层。它的核心是 ViewModel 作为中间桥梁，实现数据和视图的双向自动同步：数据变了视图自动更新，视图输入也自动写回数据。

在 Vue 中，模板是 View，组件内的 `ref`/`data` 是 Model，而 Vue 的响应式系统扮演 ViewModel 的角色。比如 `v-model` 同时处理了 View 到 Model 的输入监听和 Model 到 View 的数据渲染。

对比 MVC，MVVM 减少了手动操作 DOM 的代码，降低了视图和业务的耦合，让开发更关注数据本身。

---
三个组成：

|层|职责|前端中的对应|
|---|---|---|
|**Model**|数据与业务逻辑，负责存储数据和操作数据（如调用 API）|Vue 组件中的 `data`/`ref`、Pinia/Redux 的 store|
|**View**|用户界面，负责展示数据、监听用户操作|HTML 模板 / JSX|
|**ViewModel**|连接 Model 和 View 的桥梁，处理视图逻辑，将 Model 数据映射到 View，并监听 View 变化更新 Model|Vue 实例 / 组件实例（响应式系统）|

---
MVVM 的优点：

- **降低耦合**：View 和 Model 不直接通信，便于独立开发和测试。
    
- **减少 DOM 操作**：开发者专注数据，框架自动处理 DOM 更新。
    
- **提高可维护性**：视图逻辑（ViewModel）与业务逻辑（Model）分离。

---
#### ==🔴Vue 的响应式原理是什么？==

总结：
Vue 的响应式原理本质上是数据劫持 + 依赖收集 + 派发更新。

Vue 3 使用 Proxy 来劫持整个对象。当数据被读取时，会触发 `get`，在 `get` 里做依赖收集（`track`），记录下当前正在执行的副作用函数（比如组件渲染函数）依赖了这个数据。当数据被修改时，会触发 `set`，在 `set` 里做派发更新（`trigger`），通知所有依赖这个数据的副作用函数重新执行。

组件渲染函数本身就是一个副作用函数。所以数据变化时，渲染函数会自动重新执行，更新视图。

---
#### 虚拟 DOM 是什么？有什么作用？

总结：
虚拟 DOM 是用 JavaScript 对象来描述真实 DOM 结构的一种技术。它的核心作用是减少直接操作真实 DOM 的次数。

数据变化时，框架先在内存中生成新的虚拟 DOM 树，然后通过算法对比新旧两棵树的差异，最后只把变化的部分一次性更新到真实 DOM 上，避免了频繁的重排和重绘。

虚拟 DOM 的优点是减少 DOM 操作、支持跨平台、提升开发效率。缺点是首次渲染会多一步创建虚拟 DOM 的开销，并且需要额外内存。但实际项目中，这些代价远小于它带来的可维护性和性能优化收益。

---
### **组件：**

#### ==🔴Vue 的组件通信方式有哪些？==

1. Props / Emit（父子通信，最常用）

- **父传子**：父组件通过 `props` 把数据传给子组件。
- **子传父**：子组件通过 `$emit` 触发事件，父组件监听事件。

```vue
<!-- 父组件 -->
<Child :count="count" @increment="count++" />

<!-- 子组件 -->
<script setup>
defineProps({ count: Number })
const emit = defineEmits(['increment'])
</script>
<button @click="emit('increment')">+1</button>
```

**适用场景**：直接的父子关系，最规范、最常用的方式。

---
2. v-model（父子双向绑定）

	本质上是 `props` + `emit` 的语法糖，用于实现父子组件间的双向数据同步。

```vue
<!-- 父组件 -->
<Child v-model="message" />

<!-- 子组件 -->
<script setup>
const props = defineProps({ modelValue: String })
const emit = defineEmits(['update:modelValue'])
</script>
<input 
  :value="props.modelValue" 
  @input="emit('update:modelValue', $event.target.value)" 
/>
```

**适用场景**：表单组件、需要双向绑定的封装组件。Vue 3 支持多个 `v-model`(如 `v-model:title`)。

---
3. provide / inject（跨层级依赖注入）

	父组件用 `provide` 提供数据，任意深度的后代组件用 `inject` 获取，不需要逐层传递 props

```vue
<!-- 祖先组件 -->
<script setup>
import { provide, ref } from 'vue'
const theme = ref('dark')
provide('theme', theme)
</script>

<!-- 后代组件（任意深度） -->
<script setup>
import { inject } from 'vue'
const theme = inject('theme')
</script>
```

**适用场景**：主题、语言、用户信息等需要跨多层传递的全局配置。

**注意**：默认不是响应式的，需要传 `ref` 或 `reactive` 对象才能保持响应式。

---
4. ref（父组件访问子组件实例）

	父组件通过 `ref` 获取子组件实例，直接调用子组件暴露的方法或属性。

```vue
<!-- 父组件 -->
<Child ref="childRef" />
<button @click="childRef.focus()">聚焦</button>

<script setup>
const childRef = ref(null)
</script>

<!-- 子组件 -->
<script setup>
function focus() { /* ... */ }
defineExpose({ focus })  // <script setup> 必须显式暴露
</script>
```

**适用场景**：需要命令式调用子组件方法（如聚焦、重置表单、触发动画）。

**注意**：应该作为最后手段，优先使用 `props` 和 `emit`。

---
其他：
- Pinia
	**适用场景**：用户信息、购物车、多组件共享的复杂状态。

- `$attrs` / `$listeners`（属性透传）
	父组件传递的非 `props` 属性会自动透传给子组件的根元素，或通过 `v-bind="$attrs"` 传递给深层组件。
	
	**适用场景**：封装高阶组件、透传原生属性。

- 路由参数 / query（页面间通信）
	通过 Vue Router 的路由参数或查询参数在页面之间传递数据。
	
	**适用场景**：页面级别的跳转传参。

---
📊 总结表格

| 通信方式                   | 方向      | 适用场景   | 重要程度  |
| ---------------------- | ------- | ------ | ----- |
| **props / emit**       | 父 ↔ 子   | 直接父子通信 | 🥇 必须 |
| **v-model**            | 父 ↔ 子   | 双向绑定   | 🥇 必须 |
| **provide / inject**   | 祖先 → 后代 | 跨层级注入  | 🥇 必须 |
| **ref + defineExpose** | 父 → 子   | 命令式调用  | 🥈 常用 |
| **Pinia / Vuex**       | 全局      | 全局状态共享 | 🥈 常用 |
| **$attrs 透传**          | 父 → 子   | 属性透传   | 🥉 了解 |
| **路由参数**               | 页面间     | 页面跳转传参 | 🥉 了解 |

---
#### Props 和 Emits 如何使用？

父组件通过`props`向子组件传递数据，子组件通过`$emit`和父组件通信。
 
子组件使用 `defineProps` 声明接收的属性：
```vue
<!-- Child.vue -->
<script setup>
interface Props {
  title: string
  count?: number
}
const props = withDefaults(defineProps<Props>(), {
  count: 0
})
</script>

<template>
  <h2>{{ props.title }}</h2>
  <p>计数：{{ props.count }}</p>
</template>
```
父组件使用 `v-bind` 或简写 `:` 传递：
```vue
<!-- Parent.vue -->
<Child title="你好" :count="10" />
```

子组件使用 `defineEmits` 声明可触发的事件：
```vue
<!-- Child.vue -->
<script setup>
const emit = defineEmits<{
  (e: 'update', value: string): void
  (e: 'delete', id: number): void
}>()

function handleClick() {
  emit('update', '新数据')    // 触发事件并传递参数
}
</script>
```
父组件使用 `v-on` 或简写 `@` 监听：
```vue
<!-- Parent.vue -->
<Child @update="handleUpdate" @delete="handleDelete" />

<script setup>
function handleUpdate(value) {
  console.log('更新：', value)
}
function handleDelete(id) {
  console.log('删除：', id)
}
</script>
```

---
#### ==🔴插槽（Slot）是什么？有哪些类型？==

插槽（Slot）是 Vue 中一种**内容分发机制**，允许父组件向子组件注入模板片段，实现组件的**可复用性和灵活性**。它解决了“组件结构固定但内容可变”的问题。

1. 默认插槽（单个）
	子组件中只有一个 `<slot>`，父组件中传入的所有内容都会渲染到这个位置。
```vue
<!-- 子组件 Card.vue -->
<template>
  <div class="card">
    <slot>默认内容</slot>
  </div>
</template>

<!-- 父组件使用 -->
<script setup lang="ts">
import MyCard from './MyCard.vue'
</script>

<template>
	<Card>
	  <p>这是自定义内容</p>
	</Card>
</template>
```

2. 具名插槽（多个）
	子组件中有多个 `<slot>` 需要区分，使用 `name` 属性命名。父组件使用 `<template v-slot:名字>` 或简写 `#名字` 来指定内容插入哪个插槽。
```vue
<!-- 子组件 Layout.vue -->
<template>
  <div>
    <header><slot name="header" /></header>
    <main><slot /></main> <!-- 默认插槽，name 为 default -->
    <footer><slot name="footer" /></footer>
  </div>
</template>

<!-- 父组件 -->
<Layout>
  <template #header>
    <h1>标题</h1>
  </template>
  <p>主体内容</p>
  <template #footer>
    <p>页脚</p>
  </template>
</Layout>
```

3. 作用域插槽（数据从子传父）
	子组件在插槽上通过 `v-bind` 暴露数据，父组件通过 `v-slot` 接收并使用这些数据。这是插槽中最强大的类型，实现了**数据子传父**的能力。
```vue
<!-- 子组件 -->
<slot :user="user" :age="age"></slot>

<!-- 父组件 -->
<Child v-slot="{ user, age }">
  <p>{{ user.name }} - {{ age }}</p>
</Child>
```
在具名插槽中使用作用域数据：
```vue
<Child>
  <template #header="headerProps">
    <h1>{{ headerProps.title }}</h1>
  </template>
</Child>
```

4. 动态插槽名（进阶）
	`v-slot` 支持动态参数，可以根据变量决定插槽名。
```vue
<template #[dynamicSlotName]>
  <p>动态内容</p>
</template>
```

---
插槽的作用：

- **内容复用**：组件只管结构和逻辑，内容由使用方决定。
- **布局抽象**：把通用布局（如卡片、弹窗、布局）封装成组件，不同页面填充不同内容。
- **数据传递**：作用域插槽让子组件能够把数据交给父组件渲染，实现了逻辑与展示的分离。
- **提高可维护性**：减少重复代码，修改布局只需修改组件本身。

---
#### keep-alive 有什么作用？

`<KeepAlive>` 是一个内置组件，它的功能是在多个组件间动态切换时缓存被移除的组件实例。用于**缓存不活动的组件实例**，避免组件在切换时被销毁和重新创建。它的核心作用是**保留组件状态、减少重复渲染、提升性能**。

---
基本用法：
```vue
<template>
  <button @click="show = !show">切换</button>
  <keep-alive>
    <component :is="show ? 'CompA' : 'CompB'" />
  </keep-alive>
</template>

<script setup>
import { ref } from 'vue'
import CompA from './CompA.vue'
import CompB from './CompB.vue'
const show = ref(true)
</script>
```
---
常用配置：

|属性|类型|作用|
|---|---|---|
|`include`|字符串 / 正则 / 数组|只缓存匹配的组件（按组件 `name` 匹配）|
|`exclude`|字符串 / 正则 / 数组|排除匹配的组件，不缓存|
|`max`|数字|最多缓存多少个组件实例，超过时销毁最久未使用的（LRU）|
```vue
<!-- 以英文逗号分隔的字符串 -->
<KeepAlive include="a,b">
  <component :is="view" />
</KeepAlive>

<!-- 正则表达式 (需使用 `v-bind`) -->
<KeepAlive :include="/a|b/">
  <component :is="view" />
</KeepAlive>

<!-- 数组 (需使用 `v-bind`) -->
<KeepAlive :include="['a', 'b']">
  <component :is="view" />
</KeepAlive>
```

它会根据组件的 [`name`](https://cn.vuejs.org/api/options-misc.html#name) 选项进行匹配，所以组件如果想要条件性地被 `KeepAlive` 缓存，就必须显式声明一个 `name` 选项。

---
生命周期钩子：

被 `<keep-alive>` 包裹的组件会额外获得两个生命周期钩子：
- **`activated`**：组件被缓存后重新激活时调用。
- **`deactivated`**：组件被缓存时调用。
```vue
<script setup>
import { onActivated, onDeactivated } from 'vue'

onActivated(() => {
  // 调用时机为首次挂载
  // 以及每次从缓存中被重新插入时
})

onDeactivated(() => {
  // 在从 DOM 上移除、进入缓存
  // 以及组件卸载时调用
})
</script>
```

---
与 Router 结合（最常见场景）：

在 Vue Router 中，`<keep-alive>` 通常包裹 `<router-view>` 来实现页面级缓存：
```vue
<template>
  <router-view v-slot="{ Component }">
    <keep-alive include="UserList">
      <component :is="Component" />
    </keep-alive>
  </router-view>
</template>
```
这样，当用户从列表页进入详情页再返回时，列表页的滚动位置、筛选条件等状态得以保留。

---
注意点：

- 被 `<keep-alive>` 缓存的组件，在“切换”的过程中不会触发 `mounted` / `unmounted`，而是触发 `activated` / `deactivated`。**但如果组件是**第一次挂载，或者被彻底销毁时，它依然会触发 `mounted` 和 `unmounted`。
- 不要滥用缓存，否则可能导致内存占用过高。通过 `max` 限制缓存数量，或用 `include`/`exclude` 精确控制。
- 缓存组件的 `data` 状态始终保存在内存中，可能不是所有组件都适合缓存（如包含定时器的组件需要在 `deactivated` 中清理）。
---
### **Composition API：**
---
#### Composition API 和 Options API 有什么区别？

核心区别在于**代码的组织方式**和**逻辑复用能力**。

| 对比维度              | Options API              | Composition API      |
| ----------------- | ------------------------ | -------------------- |
| **逻辑复用**          | 依靠 mixins（有命名冲突、来源不清晰问题） | 依靠**组合式函数**（更清晰、易维护） |
| **TypeScript 支持** | 类型推导较弱                   | 天然支持 TS，类型推导好        |
| **响应式数据**         | `data()` 返回对象            | `ref` / `reactive`   |
| **代码定位**          | 同一功能的代码分散在不同选项块          | 同一功能的代码聚合在一起，更易读     |

---
#### ref 和 reactive 有什么区别？

核心区别：

| 对比维度        | `ref`                                   | `reactive`               |
| ----------- | --------------------------------------- | ------------------------ |
| **适用类型**    | **任意类型**（基本类型、对象、数组）                    | **仅对象类型**（对象、数组、Map、Set） |
| **访问方式**    | 在 JS 中需要 `.value`，模板中自动解包               | 直接访问属性，无需 `.value`       |
| **内部实现**    | 基本类型用 `getter/setter`；对象类型调用 `reactive` | 使用 `Proxy` 代理整个对象        |
| **整体替换**    | 可以替换 `.value` 为新对象，仍保持响应式               | **不能**直接替换，否则失去响应式       |
| **解构**      | 解构后若为对象属性，可能丢失响应性                       | 解构后**丢失响应性**，需用 `toRefs` |
| **模板中自动解包** | 仅顶层 ref 自动解包                            | 不涉及                      |

---
整体替换的差异（重要）：
```js
// ref 可以整体替换
const user = ref({ name: 'Alice' })
user.value = { name: 'Bob' }  // ✅ 仍保持响应式

// reactive 不能整体替换
let state = reactive({ name: 'Alice' })
// state = { name: 'Bob' }     // ❌ 失去响应式，因为代理对象被替换
state.name = 'Bob'             // ✅ 必须修改属性
```

---
解构的差异（重要）：
```js
// reactive 解构丢失响应性
const state = reactive({ count: 0, name: 'Alice' })
const { count, name } = state
count++   // ❌ 不会触发更新，因为 count 是普通值
// 需要用 toRefs 保持响应性
import { toRefs } from 'vue'
const { count, name } = toRefs(state)
count.value++  // ✅ 触发更新

// ref 包装对象后，解构也需要处理
const userRef = ref({ name: 'Alice' })
const { name } = userRef.value  // ❌ 也是普通值，需用 toRefs(userRef.value)

// 解构 `ref` 对象本身（保留响应性，非常常用）
// 组合式函数
function useCounter() {
  const count = ref(0)
  return { count } 
}
// 组件内使用
const { count } = useCounter() 
// ✅ count 依然是 Ref<number> 类型！
// 访问时需要 count.value，但在模板里可以直接 {{ count }}
```

---
#### computed 和 watch 有什么区别？

核心区别：

| 对比维度     | `computed`                      | `watch`                              |
| -------- | ------------------------------- | ------------------------------------ |
| **目的**   | **派生新状态**：根据已有数据计算出一个新值，用于模板或逻辑 | **执行副作用**：监听数据变化，执行自定义操作（如请求、DOM 操作） |
| **返回值**  | 返回一个**只读的响应式 ref**，模板中自动解包      | **没有返回值**，只执行回调                      |
| **缓存**   | **有缓存**：依赖不变，多次访问不重新计算          | **无缓存**：每次依赖变化都执行回调                  |
| **自动追踪** | 自动追踪内部用到的响应式依赖                  | 需要显式指定侦听源                            |
| **首次执行** | 懒执行：首次访问时才计算                    | 默认不立即执行，可配置 `immediate: true` 立即执行   |
| **典型场景** | 格式化数据、过滤列表、根据多个状态计算展示值          | 异步请求、保存到 localStorage、手动操作 DOM       |

---
使用场景：

|场景|推荐|
|---|---|
|需要根据已有数据**计算一个新值**，并用于模板渲染|`computed`|
|需要**监听数据变化并执行异步操作**（如请求、保存）|`watch`|
|需要**手动操作 DOM** 或调用第三方库|`watch`|
|需要**监听多个数据**，且每个变化都要执行不同逻辑|`watch`（可分开写多个）|
|需要**组合多个数据**，派生出一个展示值|`computed`|

---
**经验法则**：
- 如果你想要**一个新的响应式值**，用 `computed`。
- 如果你想要**在数据变化时做一件事**，用 `watch`。
---
补充：watchEffect：
`watchEffect` 是 `watch` 的简化版，自动追踪回调内部所有响应式依赖。
```ts
import { ref, watchEffect } from 'vue'

const count = ref<number>(0)

watchEffect(() => {
  // 自动追踪 count，不需要显式声明源
  console.log(`count 变化为 ${count.value}`)
})
```

**与 watch 的区别**：
- `watchEffect` 不需要显式指定侦听源，自动收集。
- `watchEffect` 首次会立即执行，而 `watch` 默认不执行。
- `watch` 可以获取新旧值，`watchEffect` 拿不到旧值。

| 特性       | `watch`                             | `watchEffect`           |
| -------- | ----------------------------------- | ----------------------- |
| **侦听源**  | **显式指定**：ref、getter、reactive 属性、数组等 | **自动收集**：回调中访问到的所有响应式依赖 |
| **新旧值**  | ✅ 可以拿到 `(newVal, oldVal)`           | ❌ 无法拿到旧值，只知道变化了         |
| **立即执行** | 默认**不执行**，可配置 `immediate: true`     | **始终立即执行**一次            |
| **回调参数** | `(newVal, oldVal)`                  | 无参数                     |
| **深度侦听** | 可配置 `deep: true`                    | 自动深度追踪                  |

---

| 你的场景                 | 推荐使用                           | 原因                                     |
| -------------------- | ------------------------------ | -------------------------------------- |
| **需要知道“从什么变成了什么”**   | `watch`                        | `watchEffect` 拿不到旧值                    |
| **不想在页面初始化时就执行**     | `watch`                        | `watchEffect` 会立即执行一次                  |
| **确切知道只监听哪几个数据**     | `watch`                        | 精准追踪，绝不误触发，代码好懂                        |
| **监听深层嵌套的复杂对象**      | `watchEffect` 或 `watch + deep` | `watchEffect` 天然深追踪，不用手动配 `deep: true` |
| **回调内部依赖非常多变，懒得写数组** | `watchEffect`                  | 自动收集，改代码时不用同步改依赖数组                     |

---
#### setup 函数有什么作用？

`setup` 函数是 Vue 3 组合式 API 的入口。它接收 `props` 和 `context` 两个参数，并在内部定义响应式数据、计算属性、侦听器、生命周期钩子等，最后返回一个对象暴露给模板使用。`setup` 解决了 Options API 中逻辑分散的问题，让同一个功能的代码聚合在一起，同时也便于逻辑复用，避免 mixins 的命名冲突问题和 TypeScript 集成。

在 Vue 3.2 之后，推荐使用 `<script setup>` 语法糖，它更简洁，所有顶层绑定自动暴露给模板，不需要手动 `return`。但本质上 `setup` 函数和 `<script setup>` 是等价的，只是写法不同。

---
`setup` 的参数：
```js
setup(props, context) {
  // props 是组件接收的属性（只读）
  // context 包含 attrs、slots、emit 等
}
```

- `props`：父组件传递的属性，是响应式的但只读。
    
- `context`：一个普通对象，包含：
    
    - `context.attrs`：透传属性（未在 `props` 中声明的）
        
    - `context.slots`：插槽内容
        
    - `context.emit`：触发事件的方法

---
### **Vue Router：**
---
#### Vue Router 的路由模式有哪些？

1. Hash 模式

- **创建方式**：`createWebHashHistory()`
    
- **URL 形态**：`https://example.com/#/user/123`
    
- **原理**：使用 URL 中的 `#` 部分（即 hash）来模拟路由路径。`#` 之后的内容不会发送到服务器，完全由浏览器客户端处理。Vue Router 通过监听 `hashchange` 事件来感知路由变化。
    
- **优点**：
    
    - 兼容性好，无需服务器配置
        
    - 刷新页面或直接访问带 hash 的 URL 不会出现 404
        
- **缺点**：
    
    - URL 中带有 `#`，不美观
        
    - 对 SEO 不友好（搜索引擎通常忽略 hash 部分）
        
- **适用场景**：不需要 SEO 的项目，如后台管理系统、工具类应用、纯静态站点
---
2. HTML5 History 模式

- **创建方式**：`createWebHistory()`
    
- **URL 形态**：`https://example.com/user/123`
    
- **原理**：利用 HTML5 的 `history.pushState` 和 `history.replaceState` API 来修改 URL 而不触发页面刷新，并监听 `popstate` 事件来响应浏览器前进后退。
    
- **优点**：
    
    - URL 干净美观，没有 `#`
        
    - 对 SEO 友好
        
- **缺点**：
    
    - 需要服务器配置支持：在刷新或直接访问深层路径时，服务器需要返回同一个 `index.html`（即配置 fallback），否则会 404。
        
    - 在部署到静态服务器时，需要额外的重定向规则
        
- **适用场景**：需要 SEO、对 URL 美观有要求的应用，如官网、博客、电商等面向用户的应用
---
#### 路由守卫有哪些？如何使用？

Vue Router 提供了三种层级的路由守卫：**全局守卫**、**路由独享守卫**、**组件内守卫**。它们用于在导航发生前后执行逻辑，如权限校验、登录拦截、数据预加载等。实际项目中最常用的是全局 `beforeEach` 做登录鉴权，和路由独享 `beforeEnter` 做页面级权限控制。组件内的 `beforeRouteLeave` 常用于表单未保存时阻止离开。

---
1. 全局守卫
	在 `router` 实例上注册，对所有路由生效。

- `beforeEach`（全局前置守卫）
	在每次导航**开始**时调用。常用于登录状态检查、权限判断。

- `beforeResolve`（全局解析守卫）
	在导航**确认之前**、所有组件内守卫和异步路由组件解析之后调用。适合执行最终的数据加载或权限确认。

- `afterEach`（全局后置钩子）
	导航**完成之后**调用，无法改变导航，常用于埋点、修改页面标题。
---
2. 路由独享守卫 `beforeEnter`
	定义在**路由配置对象**中，只对该路由生效。注意：只在**进入该路由时**触发，不会在参数变化时触发。也支持函数数组，按顺序执行。
---
3. 组件内守卫
	定义在组件内部，用于控制组件级的导航行为。在 Options API 和 Composition API 中写法不同。
---
完整导航流程顺序：
1. 导航触发。
2. 在离开的组件里调用 `beforeRouteLeave`。
3. 调用全局 `beforeEach`。
4. 在重用的组件里调用 `beforeRouteUpdate`。
5. 调用路由独享的 `beforeEnter`。
6. 解析异步路由组件。
7. 在新进入的组件里调用 `beforeRouteEnter`。
8. 调用全局 `beforeResolve`。
9. 导航被确认。
10. 调用全局 `afterEach`。
11. 触发 DOM 更新，执行 `beforeRouteEnter` 中传给 `next` 的回调。
---
#### 如何实现路由懒加载？

路由懒加载是指：**当路由被访问时才去加载对应的组件，而不是在应用初始化时全部加载**。它能显著减小首屏打包体积、加快初始加载速度。

---
为什么需要路由懒加载：

在没有懒加载的情况下，所有页面组件都会被打包进同一个 JS bundle。当应用变大时，首屏需要下载全部代码，导致白屏时间过长。懒加载将不同路由对应的组件拆分成独立的代码块（chunk），只有在用户真正访问该路由时才动态加载，从而优化性能和用户体验。

---
如何实现：

**核心是使用动态 `import()` 语法**来定义组件，而不是静态导入。Vue Router 会在路由被激活时自动解析并渲染该异步组件。
```ts
// router/index.ts
import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    // 静态导入：组件会打包进主 bundle
    // component: HomeView,
    // 懒加载：组件在路由访问时才加载
    component: () => import('../views/HomeView.vue'),
  },
  {
    path: '/about',
    component: () => import('../views/AboutView.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
```

---
使用命名 chunk（可选）

通过魔法注释可以为 chunk 指定名称，方便调试和优化加载策略（Webpack / Vite 均支持）：
```ts
const routes: RouteRecordRaw[] = [
  {
    path: '/user',
    component: () => import(/* webpackChunkName: "user" */ '../views/UserView.vue'),
  },
]
```

配合路由组、布局等场景：
```ts
const routes: RouteRecordRaw[] = [
  {
    path: '/admin',
    // 布局组件也可懒加载
    component: () => import('../layouts/AdminLayout.vue'),
    children: [
      {
        path: 'dashboard',
        component: () => import('../views/admin/DashboardView.vue'),
      },
    ],
  },
]
```
---
原理：
	动态 `import()` 返回一个 Promise，Vue Router 在导航时检测到组件是一个函数，会调用它并等待 Promise 解析，拿到真正的组件定义后再渲染。在等待期间，可以结合全局后置守卫或组件内的 Suspense 处理加载状态。

---
注意事项：
- **额外的网络请求**：首次访问某路由时会多一个请求，可能带来短暂延迟。可配合预加载（`<link rel="modulepreload">`）或 Vite 的 `import.meta.glob` 做预加载优化。
    
- **与服务端渲染（SSR）结合**：懒加载在 SSR 中需要特殊处理，Nuxt 等框架已自动优化。
    
- **不要过度拆分**：太细的 chunk 反而可能增加请求数量，一般按路由或功能模块分组即可。
    
- **Vite 环境**：Vite 基于 Rollup，动态导入同样实现代码分割。

---
### **Pinia：**

#### Pinia 和 Vuex 有什么区别？

| 对 比 维 度    | Vuex (4.x)                               | Pinia                         |
| ---------- | ---------------------------------------- | ----------------------------- |
| **API 风格** | 单一 store，通过 `mutations` 修改状态             | 多个独立 store，直接修改状态，无 mutations |
| **类型支持**   | TypeScript 支持较弱，需要复杂类型定义                 | 原生 TypeScript 支持，自动类型推导       |
| **模块化**    | 嵌套模块，命名空间，使用复杂                           | 扁平化 store，按需创建，天然模块化          |
| **响应式**    | 基于 Vue 3 的 `reactive`，但需访问 `store.state` | 直接基于 `reactive`/`ref`，状态访问更自然 |
| **代码体积**   | 较大                                       | 更小                            |
| **开发体验**   | 需要区分 `mutations`/`actions`，样板代码较多        | 更简洁，更接近组合式 API 风格             |

---
1. API 设计差异
	**Vuex** 要求通过 `commit` 提交 mutation 来同步修改状态，通过 `dispatch` 触发 action 来处理异步逻辑。状态修改路径严格：`state` → `getters` → `mutations` → `actions`。
	
	**Pinia** 则更简洁：直接修改 `state`，没有 `mutations`。异步逻辑也直接放在 `actions` 中。

2. TypeScript 支持
	Vuex 对 TS 支持一直不太友好，需要额外的类型标注和工具类型辅助。Pinia 从设计之初就考虑 TS，可以自动推导 state、getters、actions 的类型，无需手动标注。

3. 模块化
	Vuex 使用嵌套模块，需要命名空间（`namespaced: true`）来避免冲突，模块划分和访问较为繁琐。Pinia 则是扁平的多个独立 store，每个 store 都是一个独立函数（如 `useCounterStore`），天然隔离，无需命名空间。

4. 开发体验
	Pinia 可以使用组合式 API 风格（setup store），更符合 Vue 3 的思维。它支持在组件中直接解构（配合 `storeToRefs`），且可以直接调用 action。
---
#### Pinia 如何使用？

1. 在入口文件中创建 Pinia 实例并注册：
```ts
// main.ts
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'

const app = createApp(App)
app.use(createPinia())
app.mount('#app')
```

2. 定义 Store
```ts
// stores/user.ts
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', () => {
  // state
  const name = ref<string>('')
  const age = ref<number>(0)

  // getter
  const isAdult = computed<boolean>(() => age.value >= 18)

  // action
  function setName(newName: string): void {
    name.value = newName
  }
  function incrementAge(): void {
    age.value++
  }

  return { name, age, isAdult, setName, incrementAge }
})
```

3. 在组件中使用
```vue
<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { useCounterStore } from '@/stores/counter'
import { useUserStore } from '@/stores/user'

const counterStore = useCounterStore()
const userStore = useUserStore()

// 读取 state 和 getters：建议使用 storeToRefs 保持响应性
const { count, doubleCount } = storeToRefs(counterStore)
const { name, age, isAdult } = storeToRefs(userStore)

// actions 可以直接解构（函数不需要响应性）
const { increment, incrementAsync } = counterStore
const { setName } = userStore

function handleClick(): void {
  increment()
}
</script>

<template>
  <div>
    <p>计数：{{ count }}，双倍：{{ doubleCount }}</p>
    <button @click="increment">+1</button>
    <button @click="incrementAsync">异步+1</button>

    <p>姓名：{{ name }}，年龄：{{ age }}，成年：{{ isAdult }}</p>
    <button @click="setName('Alice')">设置姓名</button>
  </div>
</template>
```

4. 常用辅助函数
- **`$reset()`**：重置 state 到初始值。
    
- **`$patch()`**：批量修改 state。
    
- **`$subscribe()`**：监听 state 变化。
    
- **`$onAction()`**：监听 action 调用。
```ts
// 在组件 setup 内
counterStore.$subscribe((_mutation, state) => {
  console.log('state 变化了', state.count)
})

counterStore.$onAction(({ name, after, onError }) => {
  console.log(`action ${name} 开始`)
  after(() => console.log(`action ${name} 结束`))
  onError((err) => console.error(`action ${name} 出错`, err))
})
```

5. 持久化（可选）
	Pinia 本身不内置持久化，可配合插件 `pinia-plugin-persistedstate` 实现自动存储到 `localStorage`。

```ts
// main.ts
import { createPinia } from 'pinia'
import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'

const pinia = createPinia()
pinia.use(piniaPluginPersistedstate)
app.use(pinia)
```

在 Store 中开启：
```ts
export const useUserStore = defineStore('user', {
  state: () => ({ name: '' }),
  persist: true  // 自动持久化到 localStorage
})
```
---

### **补充 · `nextTick` 为什么需要？**

Vue 的 DOM 更新是**异步批量**的：改完响应式数据不会立刻重渲染，而是把更新推到微任务队列，同一轮多次修改只渲染一次。所以改完数据立刻读 DOM，拿到的还是旧的 —— `await nextTick()` 等这一轮刷完。

典型场景：`v-if` 切换后要拿新元素引用、`el.scrollIntoView()`、图表要在容器有尺寸之后初始化。

---
### **补充 · 组件上的 `v-model` 是怎么实现的？**

本质是「一个 prop + 一个事件」的语法糖：

```vue
<MyInput v-model="text" />
<MyInput :modelValue="text" @update:modelValue="text = $event" />
```

子组件 `defineProps({ modelValue: String })` + `emit('update:modelValue', v)`；Vue 3.4+ 可以 `const model = defineModel()`。多个绑定写 `v-model:title`，对应 prop 名就是 `title`。与 Vue 2 `.sync` 的区别：Vue 3 统一成了 `v-model` 的参数形式。

---
### **补充 · Vue 3 的 diff 和 Vue 2 有什么区别？**

- **Vue 2**：双端对比，四个指针（旧头/旧尾/新头/新尾）两两比较，命中四种情况之一就复用；都没命中才建 key → index 映射表去查。
- **Vue 3**：先「掐头去尾」把相同的前缀和后缀跳过，中间那段如果乱序，就求**最长递增子序列**，只有不在子序列里的节点需要移动 DOM。

为什么 LIS 能少移动：`[A B C D]` → `[D A B C]`，按旧顺序找最长递增子序列是 `[A B C]`，只需把 `D` 移到最前面（1 次 DOM 移动），而不是 4 次。

另外 Vue 3 在编译期做了静态提升、Patch Flag、Block Tree，能跳过大量不需要比较的节点——**「Vue 3 比 Vue 2 快」是这三条叠加的结果，不是 diff 算法单独变快了**。

---
# react（18）
## 经典面试题
### **基础概念：**

#### React 有什么特点？

1. 声明式编程
	React 采用声明式范式，你只需描述 UI 应该长什么样（状态 -> 视图），当数据变化时 React 自动更新 DOM。相比命令式操作 DOM，代码更简洁、可预测。
```jsx
function Counter() {
  const [count, setCount] = useState<number>(0);
  return (
    <button onClick={() => setCount(count + 1)}>
      Count: {count}
    </button>
  );
}
```

2. 组件化与函数式组件
	React 应用由组件构成。现代 React 以**函数组件**为主，配合 **Hooks** 管理状态和副作用。组件可以组合、复用，逻辑清晰。
```jsx
interface UserCardProps {
  name: string;
  age: number;
}
function UserCard({ name, age }: UserCardProps) {
  return <div>{name} - {age}</div>;
}
```

3. 单向数据流
	数据通过 `props` 从父组件流向子组件，子组件不能直接修改父组件的状态，只能通过回调函数（如 `onChange`）向父组件传递信息。这种单向流让数据变化可追踪，便于调试。

4. 虚拟 DOM 与高效更新
	React 使用虚拟 DOM 描述 UI，当状态变化时，通过 Diff 算法对比新旧虚拟 DOM，找出最小差异并批量更新真实 DOM，减少不必要的 DOM 操作。React 16 引入 Fiber 架构，实现可中断的异步渲染，进一步提升性能。

5. 函数式编程思想
	React 鼓励不可变数据、纯组件、高阶组件等函数式概念。Hooks 让函数组件拥有状态和生命周期能力，同时保持了函数式风格。

6. 灵活性与可扩展性
	React 本身只关注 UI 层，不强制项目结构或工具链。你可以自由搭配 TypeScript、Vite、Next.js 等，适应各种规模的项目。
---
#### 什么是虚拟 DOM？有什么作用？

虚拟 DOM 的作用：

1. 减少直接操作真实 DOM 的性能开销
	真实 DOM 操作是昂贵的：每次修改都可能引起浏览器重排（Reflow）和重绘（Repaint），频繁操作会导致卡顿。虚拟 DOM 将多次 DOM 操作合并为一次最小化更新，避免不必要的渲染。

2. 跨平台能力
	虚拟 DOM 本质上是 JavaScript 对象，与平台无关。它不仅可以渲染到浏览器的 DOM，还可以渲染到原生移动端（React Native）、小程序、Canvas、WebGL 等。这是“一次编写，多处渲染”的基础。

3. 提升开发体验
	开发者不再需要手动操作 DOM，只需关注数据状态。框架负责将状态高效地映射为 DOM 更新，代码更声明式、易维护。
---
工作流程：

1. **首次渲染**：组件渲染生成虚拟 DOM，然后根据虚拟 DOM 创建真实 DOM 并插入页面。
    
2. **数据更新**：组件重新渲染，产生新的虚拟 DOM 树。
    
3. **Diff 对比**：比较新旧虚拟 DOM 树，找出需要更新的部分。
    
4. **Patch 更新**：只将变化的部分更新到真实 DOM。
---
优缺点：

**优点**：

- 减少不必要的 DOM 操作，性能较好。
- 跨平台，可渲染到不同目标。
- 简化开发，组件逻辑清晰。

**缺点**：

- 首次渲染需要创建虚拟 DOM 并生成真实 DOM，比直接操作 DOM 慢。
- 内存中需要额外保存虚拟 DOM 树。
- 对于极其简单的应用，直接操作 DOM 可能更高效，但虚拟 DOM 的性能损失通常可忽略。
---
#### 什么是 JSX？

JSX 是 JavaScript 的一种语法扩展，允许在 JavaScript 中书写类似 HTML 的标记。它让 UI 描述更直观，本质会被编译成 `React.createElement` 调用。JSX 支持嵌入表达式、组件嵌套、属性使用 camelCase。在 TypeScript 中，使用 `.tsx` 文件，可以获得完整的类型提示。JSX 默认转义内容，能有效防止 XSS 攻击。

---
为什么使用 JSX？

- **直观描述 UI**：比手动调用 `createElement` 更接近视觉结构，可读性强。
    
- **与 JavaScript 无缝融合**：可以在其中嵌入任意表达式（通过 `{}`），实现动态渲染。
    
- **编译器优化**：现代编译（如 React 17+ 的自动 JSX 转换）可进一步优化运行性能。

---
#### React 的单向数据流是什么？

React 的单向数据流是指**数据只能从父组件通过 `props` 向下传递给子组件**，子组件不能直接修改父组件的状态。如果子组件需要改变父组件的数据，必须通过父组件传递下来的**回调函数**来通知父组件，由父组件自己更新状态。

- **数据流向**：父 → 子（通过 `props`）
    
- **事件流向**：子 → 父（通过回调函数）
    
- **状态所有者**：状态总是由唯一的组件拥有，子组件只负责展示和触发事件
---
父组件
```jsx
import { useState } from 'react'

interface ParentProps {}

function Parent(_props: ParentProps) {
  const [count, setCount] = useState<number>(0)

  // 定义回调函数，供子组件调用
  const handleIncrement = (): void => {
    setCount(prev => prev + 1)
  }

  return (
    <div>
      <h2>当前计数：{count}</h2>
      {/* 通过 props 传递数据和回调 */}
      <Child count={count} onIncrement={handleIncrement} />
    </div>
  )
}
```

子组件：
```jsx
interface ChildProps {
  count: number
  onIncrement: () => void
}

function Child({ count, onIncrement }: ChildProps) {
  return (
    <div>
      <p>从父组件接收的计数：{count}</p>
      {/* 通过调用父组件传入的回调来请求更新 */}
      <button onClick={onIncrement}>+1</button>
    </div>
  )
}
```

---
单向数据流的好处：

1. **数据变化可预测**：状态只有一个所有者，修改路径清晰，不会出现多个组件同时修改同一数据导致的混乱。
    
2. **易于调试**：当数据出错时，可以沿着 `props` 的流向快速定位是哪个组件传入或修改的。
    
3. **组件解耦**：子组件不依赖父组件的内部实现，只需要知道 `props` 和回调的契约，组件复用性更高。
    
4. **性能优化友好**：因为数据是单向的，React 可以更容易地判断哪些组件需要更新（配合 `memo`、`useMemo` 等）。
---
### **组件：**

#### 函数组件和类组件有什么区别？

核心区别：

|对比维度|函数组件|类组件|
|---|---|---|
|**定义方式**|普通函数，接收 `props` 返回 JSX|继承 `React.Component` 的类|
|**状态管理**|`useState` Hook|`this.state` + `this.setState`|
|**生命周期**|`useEffect` 等 Hooks 模拟|`componentDidMount`、`componentDidUpdate` 等|
|**this 绑定**|无 `this`，不需要绑定|需要手动绑定 `this`（如 `this.handleClick = this.handleClick.bind(this)`）|
|**代码复用**|自定义 Hooks|HOC、render props|
|**性能**|无实例化开销，更轻量|有类实例开销|
|**未来趋势**|✅ 官方推荐，主流|遗留代码中仍存在，不再重点发展|

---
关键区别详解：

1. 状态管理
	类组件使用 `this.state` 和 `this.setState`，函数组件使用 `useState` Hook。类组件的状态始终是对象，函数组件的状态可以是任意类型，且每个状态独立。

2. 生命周期
	类组件有完整的生命周期方法，函数组件通过 `useEffect` 统一处理副作用。`useEffect` 可以模拟挂载、更新、卸载三个阶段，但思维模型不同：类组件关注“在哪个生命周期做什么”，函数组件关注“哪些数据变化后执行什么副作用”。

3. this 绑定
	类组件中方法默认不绑定 `this`，需要手动绑定或用箭头函数。函数组件没有 `this`，天然规避了这个问题。

4. 代码复用
	类组件复用逻辑依赖 HOC 或 render props，容易产生嵌套地狱。函数组件通过自定义 Hooks 提取逻辑，更简洁、更灵活。

5. 性能
	函数组件没有类实例化的开销，理论上更轻量。React 团队也明确表示函数组件 + Hooks 是未来的方向，类组件不再添加新特性。
---
为什么函数组件成为主流？

- **Hooks 解决了逻辑复用难题**：自定义 Hooks 比 HOC 和 render props 更优雅。
    
- **更简洁**：没有 `this` 绑定、没有构造函数、代码量更少。
    
- **更好的 TypeScript 支持**：函数组件的类型推导比类组件更自然。
    
- **React 官方推荐**：官方文档、新特性、生态库都围绕函数组件设计。
---
#### Props 是什么？如何使用？

Props 是 React 中父组件向子组件传递数据的只读对象。在函数组件中，props 就是函数的参数，通过解构来使用。通常我会用 TypeScript 的 interface 来定义 props 的类型，包括可选属性、默认值和回调函数类型。子组件不能直接修改 props，如果需要修改，需要调用父组件传入的回调函数。另外，children 是一种特殊的 prop，用于传递组件的子节点内容。

---
- **数据从父组件流向子组件**：父组件通过 JSX 属性（attributes）把数据传递给子组件。
    
- **只读性**：子组件接收到的 props 是**不可变的**。如果子组件需要修改数据，必须通过父组件传递的回调函数来请求更新。
    
- **本质**：对于函数组件，props 就是函数的参数；对于类组件，props 可以通过 `this.props` 访问。
---
Props 和 State 的区别：

| 特性       | Props     | State            |
| -------- | --------- | ---------------- |
| **定义来源** | 父组件传入     | 组件内部定义           |
| **可变性**  | 只读，不可修改   | 可修改（通过 setState） |
| **所属者**  | 父组件拥有     | 组件自身拥有           |
| **用途**   | 配置组件，传递数据 | 管理组件内部动态数据       |

---

常见模式

1. children（子内容传递）
```tsx
interface CardProps {
  title: string;
  children?: React.ReactNode;  // 子节点类型
}

function Card({ title, children }: CardProps) {
  return (
    <div className="card">
      <h2>{title}</h2>
      <div>{children}</div>
    </div>
  );
}

// 使用
<Card title="用户信息">
  <p>这里是卡片内容</p>
</Card>
```
---
#### 受控组件和非受控组件有什么区别？

| 对比维度     | 受控组件                            | 非受控组件                                    |
| -------- | ------------------------------- | ---------------------------------------- |
| **数据来源** | React `state`                   | DOM 内部状态（通过 `ref` 读取）                    |
| **更新方式** | `value` + `onChange` 手动更新 state | `defaultValue` / `defaultChecked` 仅设置初始值 |
| **获取值**  | 直接访问 state                      | 通过 `ref` 访问 DOM 节点                       |
| **实时校验** | ✅ 容易，每次变化都能捕获                   | ❌ 困难，需在提交时或通过 `onChange` 补丁              |
| **代码量**  | 较多（每个字段需 state 和 handler）       | 较少                                       |
| **性能**   | 每次输入触发 re-render（可优化）           | 输入不触发 re-render                          |
| **适用场景** | 需要实时校验、联动、动态表单                  | 简单表单、文件上传、与第三方 DOM 库集成                   |

---
- ### 受控组件
	表单元素的值由 React state 控制，用户输入时通过 `onChange` 更新 state。
```tsx
import { useState } from 'react'

function ControlledInput() {
  const [value, setValue] = useState<string>('')

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>): void => {
    setValue(e.target.value)
  }

  return (
    <div>
      <input type="text" value={value} onChange={handleChange} />
      <p>当前输入：{value}</p>
    </div>
  )
}
```

**优点**：
- 数据流清晰，state 是唯一数据源。
    
- 方便实时校验、格式化（如手机号加空格）。
    
- 组件间联动容易（一个字段变化影响其他字段）。

**缺点**：
- 每个字段都需要 state 和 handler，代码量较大。
    
- 每次输入都可能触发 re-render（可通过 `useMemo`、`useDeferredValue` 优化）。
---
- ### 非受控组件
	表单元素的值由 DOM 自己维护，React 不管理值，只在需要时通过 `ref` 读取。
```tsx
import { useRef } from 'react'

function UncontrolledInput() {
  const inputRef = useRef<HTMLInputElement>(null)

  const handleSubmit = (): void => {
    console.log('输入值：', inputRef.current?.value)
  }

  return (
    <div>
      <input type="text" defaultValue="" ref={inputRef} />
      <button onClick={handleSubmit}>提交</button>
    </div>
  )
}
```

**优点**：
- 代码简洁，不需要为每个字段写 state 和 onChange。
    
- 输入时不会触发 re-render，性能较好。
    
- 适合与文件输入（`<input type="file">`）或第三方库配合。

**缺点**：

- 无法实时校验，需要在提交时或通过额外的 `onChange` 弥补。
    
- 数据流不如受控组件清晰，调试稍难。
---
如何选择？

|场景|推荐方式|
|---|---|
|需要实时校验、动态格式化、字段联动|受控组件|
|简单表单且只在提交时校验|非受控组件|
|文件上传（`<input type="file">`）|非受控组件（文件输入本身就是非受控）|
|与第三方 DOM 库（如富文本编辑器）集成|非受控组件 + `ref`|

---
### **Hooks：**

#### 什么是 Hooks？为什么要使用 Hooks？

Hooks 是 React 16.8 引入的一组函数，允许你在**函数组件**中使用状态、生命周期以及其他 React 特性。在 Hooks 出现之前，函数组件只能是无状态组件，无法使用 `state` 或生命周期方法；类组件则必须依赖 `this` 和复杂的生命周期。

---
**核心 Hooks 速览：**

|Hook|作用|
|---|---|
|`useState`|在函数组件中添加局部状态|
|`useEffect`|处理副作用（如请求、订阅、DOM 操作）|
|`useContext`|订阅 React Context|
|`useReducer`|管理复杂状态逻辑|
|`useCallback`|记忆函数引用，避免不必要的重渲染|
|`useMemo`|记忆计算结果|
|`useRef`|获取 DOM 引用或保存可变值（不触发渲染）|

---
Hooks 解决了类组件长期存在的三大痛点：

1. 逻辑复用困难
	类组件复用逻辑主要依赖**高阶组件（HOC）**和 **render props**，会产生“嵌套地狱”，使组件树难以阅读。Hooks 允许你通过**自定义 Hook** 提取可复用的逻辑，代码更扁平、直观。

2. 复杂组件难以理解
	类组件中，同一个功能的代码会被拆分到不同的生命周期方法里（如 `componentDidMount`、`componentDidUpdate`、`componentWillUnmount`），导致逻辑分散。Hooks 让你可以**按功能聚合代码**，而不是按生命周期分割。

3. 类组件自身的繁琐问题
- **`this` 绑定**：类组件需要手动绑定 `this`，容易出错。
- **样板代码多**：构造函数、super、render 等。
- **函数组件更轻量**：没有实例化开销，配合 TypeScript 类型推导也更好。
---
#### useState 和 useEffect 如何使用？

- useState：
	`useState` 用于在函数组件中声明状态变量，返回一个包含当前值和更新函数的数组。

1. 函数式更新（依赖前一个状态）
```tsx
const [count, setCount] = useState<number>(0)

// 推荐：使用函数式更新，避免闭包陷阱
const increment = () => {
  setCount(prev => prev + 1)
}
```

2. 更新对象状态（合并 vs 替换）
	React 的 `useState` 更新对象时**不会自动合并**，需要手动展开旧状态：
```tsx
const [form, setForm] = useState<{ name: string; age: number }>({
  name: '',
  age: 0
})

// 错误：会丢失 name 字段
// setForm({ age: 30 })

// 正确：展开旧状态
setForm(prev => ({ ...prev, age: 30 }))
```
---
- useEffect
	`useEffect` 用于在函数组件中执行副作用，如数据请求、DOM 操作、订阅等。它在每次渲染后执行（可配置依赖）。

1. 基本用法（每次渲染后执行）
```tsx
import { useState, useEffect } from 'react'

function Example() {
  const [count, setCount] = useState<number>(0)

  useEffect(() => {
    console.log('组件渲染了，count =', count)
  })

  return <button onClick={() => setCount(c => c + 1)}>+1</button>
}
```

2. 依赖数组控制执行时机
```tsx
useEffect(() => {
  console.log('仅在 count 变化时执行')
}, [count]) // 依赖数组

useEffect(() => {
  console.log('仅在组件首次挂载时执行一次')
}, []) // 空数组，相当于 componentDidMount
```

3. 清理副作用（卸载或更新前）
```tsx
useEffect(() => {
  const timer = setInterval(() => {
    console.log('每秒执行')
  }, 1000)

  // 清理函数：组件卸载或依赖变化前执行
  return () => {
    clearInterval(timer)
  }
}, [])
```

4. 数据请求（带取消和错误处理）
```tsx
import { useState, useEffect } from 'react'

interface User {
  id: number
  name: string
}

function UserList() {
  const [users, setUsers] = useState<User[]>([])
  const [loading, setLoading] = useState<boolean>(true)

  useEffect(() => {
    let ignore = false

    async function fetchUsers() {
      try {
        const res = await fetch('/api/users')
        const data: User[] = await res.json()
        if (!ignore) setUsers(data)
      } catch (error) {
        console.error('请求失败', error)
      } finally {
        setLoading(false)
      }
    }

    fetchUsers()

    // 清理函数：防止组件卸载后设置状态
    return () => {
      ignore = true
    }
  }, [])

  if (loading) return <p>加载中...</p>
  return <ul>{users.map(u => <li key={u.id}>{u.name}</li>)}</ul>
}
```

5. 监听多个依赖
```tsx
const [search, setSearch] = useState<string>('')
const [page, setPage] = useState<number>(1)

useEffect(() => {
  console.log('search 或 page 变化了')
  // 重新请求数据
}, [search, page])
```
---
注意事项与常见陷阱：

| 问题          | 说明                                                                      |
| ----------- | ----------------------------------------------------------------------- |
| **闭包陷阱**    | `useEffect` 中的回调若依赖状态，但未在依赖数组中声明，会拿到旧值。解决：加入依赖或使用函数式更新。                 |
| **依赖数组**    | 遗漏依赖会导致 bug；过度添加会导致不必要的执行。使用 ESLint 的 `react-hooks/exhaustive-deps` 规则。 |
| **对象/数组依赖** | 若依赖数组中是对象或数组，需注意引用变化。可以使用 `useMemo` 或序列化比较。                             |
| **异步更新**    | `useState` 的更新是异步的，不能在同一函数内立即读取新值。                                      |
| **重复执行**    | `useEffect` 中若直接调用 `setState` 且无依赖，会导致无限循环。                             |

---
#### useEffect 的依赖数组有什么作用？

`useEffect` 的依赖数组用于**控制副作用函数的执行时机**，它告诉 React：只有当数组中的值在两次渲染之间发生变化时，才重新执行该副作用。

---
三种情况：

|依赖数组写法|执行时机|类比|
|---|---|---|
|**不传**|每次渲染后都执行|无限制|
|**传空数组 `[]`**|仅在组件**首次挂载后**执行一次|`componentDidMount`|
|**传 `[a, b]`**|首次挂载后执行，之后每当 `a` 或 `b` 变化时再执行|`componentDidUpdate`（但更精确）|

---
React 使用依赖数组来**跳过不必要的副作用执行**，避免性能浪费和潜在 bug。**避免每次渲染都执行**、**只在特定数据变化时执行**、清理函数与依赖数组的关系、如果副作用返回了清理函数，React 会在**下一次副作用执行前**或**组件卸载时**调用它。依赖数组变化时，会先执行旧副作用的清理函数，再执行新副作用。

---
 常见陷阱
- **遗漏依赖**：副作用内部使用了某个响应式值，但未在依赖数组中声明，会导致闭包拿到旧值。可通过 ESLint 的 `react-hooks/exhaustive-deps` 规则自动检查。
    
- **依赖数组中使用对象/数组**：因为它们每次渲染都是新引用，可能导致副作用每次都执行。可以使用 `useMemo` 或基本类型字段作为依赖。
    
- **空数组“谎言”**：如果副作用内确实依赖了外部变量，却写成空数组，就会产生逻辑错误。
---
#### useMemo 和 useCallback 有什么区别？

核心区别：

`useMemo` 和 `useCallback` 都是 React 的性能优化 Hook，核心作用都是**缓存**，避免组件每次重新渲染时做无意义的计算或创建新引用。

两者的核心区别在于**缓存的内容不同**：

- **`useMemo`** 缓存的是函数的**返回值（计算结果）**。
    
- **`useCallback`** 缓存的是**函数本身（函数引用）**。

本质上，`useCallback(fn, deps)` 等价于 `useMemo(() => fn, deps)`。

---
**核心对比**

| **特性**   | **useMemo**   | **useCallback** |
| -------- | ------------- | --------------- |
| **缓存目标** | 计算结果（值/对象/数组） | 函数引用            |
| **返回值**  | 回调函数执行后的结果    | 传入的回调函数本身       |
| **常见场景** | 昂贵计算、派生数据     | 传给子组件的事件回调      |

---
**代码示例**

1. `useMemo`：避免重复计算或保持引用稳定

当 `count` 变化时，如果 `list` 没变，`filteredList` 不会重新过滤计算。
```ts
import { useMemo } from 'react';

interface ListItem {
  id: string | number;
  active: boolean;
}

interface Props {
  list: ListItem[];
}

export function ListView({ list }: Props) {
  // 自动推导 filteredList 为 ListItem[]
  const filteredList = useMemo(() => {
    return list.filter((item) => item.active);
  }, [list]);

  return <div>激活数量：{filteredList.length}</div>;
}
```

2. `useCallback`：避免子组件不必要的重渲染

在 React 中，父组件每次渲染都会重新创建函数。如果把函数传给被 `React.memo` 包裹的子组件，用 `useCallback` 可以保持函数引用不变，从而跳过子组件渲染。
```ts
import { memo, useCallback, useState } from 'react';

interface ExpensiveChildProps {
  onClick: () => void;
}

const ExpensiveChild = memo(function ExpensiveChild({ onClick }: ExpensiveChildProps) {
  return <button onClick={onClick}>点击子组件</button>;
});

export function Parent() {
  const [count, setCount] = useState<number>(0);

  // 自动推导 handleClick 为 () => void
  const handleClick = useCallback(() => {
    console.log('Clicked:', count);
    setCount((prev) => prev + 1);
  }, [count]);

  return <ExpensiveChild onClick={handleClick} />;
}
```
---
### 使用建议

- **不要滥用**：缓存本身也有内存和依赖项对比的开销。简单的计算或普通原生 DOM 元素（如 `<button onClick={...}>`）通常不需要使用它们。
    
- **配合 `React.memo`**：单独用 `useCallback` 往往没有优化效果，通常需要配合 `React.memo` 包裹的子组件，或者作为 `useEffect` 的依赖项时才有意义。

---
#### 如何自定义 Hooks？

|Hook|返回值|用途|
|---|---|---|
|`useMemo`|缓存**计算结果**（值）|记忆化昂贵计算，依赖不变时跳过重新计算|
|`useCallback`|缓存**函数引用**|记忆化函数，避免因函数引用变化导致子组件重渲染|

简单记忆：`useMemo` 返回一个**值**，`useCallback` 返回一个**函数**。

---
- useMemo：缓存计算结果

```tsx
import { useMemo, useState } from 'react'

interface Item {
  id: number
  name: string
}

function ExpensiveList({ items }: { items: Item[] }) {
  const [filter, setFilter] = useState<string>('')

  // 只有 items 或 filter 变化时才重新计算过滤结果
  const filteredItems = useMemo<Item[]>(() => {
    console.log('重新计算过滤列表')
    return items.filter(item => item.name.includes(filter))
  }, [items, filter])

  return (
    <ul>
      {filteredItems.map(item => (
        <li key={item.id}>{item.name}</li>
      ))}
    </ul>
  )
}
```

 - useCallback：缓存函数引用
```tsx
import { useCallback, useState } from 'react'

interface ChildProps {
  onClick: () => void
}

const MemoizedChild = React.memo(function Child({ onClick }: ChildProps) {
  console.log('子组件渲染')
  return <button onClick={onClick}>点击</button>
})

function Parent() {
  const [count, setCount] = useState<number>(0)
  const [other, setOther] = useState<number>(0)

  // 只有 count 变化时才创建新函数，否则保持引用不变
  const handleClick = useCallback(() => {
    setCount(prev => prev + 1)
  }, [count])

  return (
    <div>
      <MemoizedChild onClick={handleClick} />
      <button onClick={() => setOther(o => o + 1)}>更新 other</button>
    </div>
  )
}
```
---
使用场景：

|场景|推荐|
|---|---|
|复杂计算（如大数据过滤、排序）|`useMemo`|
|传给子组件的回调函数，且子组件用 `React.memo` 包裹|`useCallback`|
|依赖数组中的对象/数组需要保持引用稳定|`useMemo`|
|自定义 Hook 返回的函数需要稳定引用|`useCallback`|

---
注意事项：

- **不要过度使用**：它们本身有内存和比较开销，不是所有函数和值都需要缓存。优先考虑代码可读性。
    
- **依赖数组遗漏**会导致缓存不更新，产生 bug。使用 ESLint 的 `react-hooks/exhaustive-deps` 规则检查。
    
- **React Compiler**（实验阶段）未来可能自动优化，减少手动使用这些 Hook 的需求。
---
### **性能优化：**

#### React 如何进行性能优化？

React 性能优化的核心目标是**减少不必要的组件重新渲染**和**降低首屏加载时间**。

---
- 避免不必要的重新渲染

1. `React.memo`：包裹函数组件，对 props 进行浅比较
	当父组件重新渲染时，如果子组件的 props 没有变化，`React.memo` 可以跳过子组件的渲染。
```tsx
import { memo } from 'react'

interface ChildProps {
  name: string
}

const Child = memo(function Child({ name }: ChildProps) {
  console.log('Child 渲染')
  return <div>{name}</div>
})

function Parent() {
  const [count, setCount] = useState<number>(0)
  const [name, setName] = useState<string>('Alice')

  return (
    <div>
      <Child name={name} />
      <button onClick={() => setCount(c => c + 1)}>count: {count}</button>
    </div>
  )
}
// 点击按钮更新 count 时，name 未变，Child 不会重新渲染
```
---
2. `useCallback`：稳定函数引用，配合 `React.memo`
	把回调函数传给 `React.memo` 包裹的子组件时，如果每次父组件渲染都创建新函数，会导致 `memo` 失效。用 `useCallback` 保持引用稳定。
```tsx
const handleClick = useCallback(() => {
  setCount(c => c + 1)
}, [])

<Child onClick={handleClick} />
```
---
3. `useMemo`：缓存昂贵计算结果
```tsx
const sortedList = useMemo<Item[]>(() => {
  return items.slice().sort((a, b) => a.score - b.score)
}, [items])
```
---
- 代码分割与懒加载
	使用 `React.lazy` + `Suspense` 实现组件懒加载，减少首屏 JS 体积。路由级别的懒加载最为常见。
```tsx
import { lazy, Suspense } from 'react'

const Dashboard = lazy(() => import('./pages/Dashboard'))

function App() {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Dashboard />
    </Suspense>
  )
}
```
配合 `React Router`，在路由配置中使用动态 `import`。

---
- 列表渲染优化

1. 使用稳定且唯一的 `key`
	避免使用数组索引作为 `key`。索引在列表顺序改变时会导致错误的复用和状态错乱。
```tsx
{items.map(item => (
  <ListItem key={item.id} item={item} />
))}
```

2. 长列表虚拟化
	对于上千条数据的列表，只渲染可视区域内的元素。常用库：`react-window`、`react-virtualized`。
```tsx
import { FixedSizeList } from 'react-window'

<FixedSizeList
  height={600}
  width="100%"
  itemCount={items.length}
  itemSize={50}
>
  {({ index, style }) => (
    <div style={style}>{items[index].name}</div>
  )}
</FixedSizeList>
```
---
- 状态管理优化

1. 状态局部化
	不要把所有状态都放在顶层组件。将状态放到实际使用它的组件中，减少重渲染范围。

2. 拆分 Context，避免大范围更新
	如果 Context 的 value 频繁变化，所有消费该 Context 的组件都会重渲染。可以将不同关注点拆成多个 Context，或使用状态管理库（如 Zustand、Redux Toolkit）。
```tsx
const ThemeContext = createContext<string>('light')
const UserContext = createContext<User | null>(null)
```

3. 使用 `useReducer` 管理复杂状态，减少依赖
---
- 不可变数据
	不可变数据能让浅比较（`React.memo`、`shouldComponentUpdate`）正确工作。可以使用 `immer` 简化不可变更新。
```tsx
import produce from 'immer'

const nextState = produce(state, draft => {
  draft.user.name = 'Bob'
})
```
---
- 请求与副作用优化

1. 防抖与节流
	对于高频触发的请求（如搜索输入），使用防抖；对于滚动、resize 等，使用节流。

2. 数据缓存与请求去重
	使用 `React Query`、`SWR` 等库缓存请求结果，避免重复请求。

3. `useEffect` 依赖数组正确设置，避免无限循环和多余副作用
---
- 构建优化

- 生产构建：`npm run build` 会进行代码压缩、tree shaking。
    
- 分析 bundle：使用 `source-map-explorer` 或 `vite-bundle-visualizer` 定位大依赖。
    
- 第三方库按需引入：如 `import debounce from 'lodash/debounce'` 而不是 `import _ from 'lodash'`。
---
- 使用性能分析工具

- **React DevTools Profiler**：录制渲染，找出耗时组件。
    
- **Chrome Performance**：分析 JS 执行和渲染。
    
- **why-did-you-render**：开发环境检测无谓重渲染。
---
- 展望：React Compiler（实验）
	React 官方编译器可自动进行记忆化（memo、useMemo、useCallback），未来可能减少手动优化代码。目前处于实验阶段，需谨慎使用。
---
#### 什么是 React.memo？

`React.memo` 是一个高阶组件（HOC），用于**包裹函数组件**，对组件的 `props` 进行**浅比较**。只有当 `props` 发生变化时，组件才会重新渲染；如果 `props` 没有变化，React 会跳过渲染并复用上一次的结果。

---
1. 作用

- **避免不必要的重新渲染**：当父组件重新渲染时，如果传给子组件的 `props` 没有变化，`React.memo` 可以阻止子组件跟着重新渲染。
    
- **性能优化**：适合渲染开销大、且 `props` 变化不频繁的组件。
---
2. 示例
```tsx
import { memo } from 'react'

interface UserCardProps {
  name: string
  age: number
}

// 使用 memo 包裹函数组件
const UserCard = memo(function UserCard({ name, age }: UserCardProps) {
  console.log('UserCard 渲染')
  return <div>{name} - {age}岁</div>
})

function Parent() {
  const [count, setCount] = useState<number>(0)
  const [user, setUser] = useState<{ name: string; age: number }>({
    name: 'Alice',
    age: 30
  })

  return (
    <div>
      <UserCard name={user.name} age={user.age} />
      <button onClick={() => setCount(c => c + 1)}>count: {count}</button>
    </div>
  )
}
```
当点击按钮更新 `count` 时，父组件 `Parent` 重新渲染，但 `UserCard` 的 `props`（`name` 和 `age`）没有变化，所以 `UserCard` 不会重新渲染，控制台不会打印 “UserCard 渲染”。

---
3. 浅比较的局限

`React.memo` 默认进行**浅比较**：对于基本类型，比较值；对于对象和数组，只比较引用。如果父组件每次渲染都创建新的对象或数组（即使内容相同），`React.memo` 会认为 `props` 变了，从而重新渲染子组件。

```tsx
// 错误示例：每次渲染都创建新对象
<Child user={{ name: 'Alice' }} />
```

解决方法是：
- 使用 `useMemo` 保持对象引用稳定。
    
- 使用 `useCallback` 保持函数引用稳定。
    
- 传入 `React.memo` 第二个参数（自定义比较函数）进行深度比较（不推荐频繁使用，有性能开销）。
---
4. 自定义比较函数

`React.memo` 的第二个参数是一个比较函数，返回 `true` 表示不重新渲染，返回 `false` 表示重新渲染。

```tsx
const UserCard = memo(
  function UserCard({ name, age }: UserCardProps) {
    return <div>{name} - {age}岁</div>
  },
  (prevProps, nextProps) => {
    return prevProps.name === nextProps.name && prevProps.age === nextProps.age
  }
)
```

5. 注意事项

- **不要滥用**：`React.memo` 本身有比较开销。对于简单组件，可能不划算。应先用 Profiler 定位性能瓶颈。
    
- **配合 `useCallback` 和 `useMemo`**：当 `props` 包含函数或对象时，需要先保证它们的引用稳定，否则 `React.memo` 失效。
    
- **类组件**：类组件应使用 `PureComponent` 或 `shouldComponentUpdate`，而不是 `React.memo`。
---
#### 虚拟 DOM 的 Diff 算法是怎样的？

虚拟 DOM 的 Diff 算法用于在状态变化时高效地对比新旧两棵虚拟 DOM 树，找出最小差异并更新真实 DOM。React 和 Vue 的 Diff 算法都基于三个核心假设，但在实现上有差异。

---
- 核心假设（将 O(n³) 降到 O(n)）

1. **只做同层比较**：不跨层级比较节点。跨层级移动的节点直接销毁重建。
    
2. **节点类型不同，直接替换**：`div` 变 `p` 时，不比较其子节点，直接销毁旧节点并创建新节点。
    
3. **通过 `key` 识别可复用节点**：同一层级下，`key` 相同的节点会被复用，只更新其属性和子节点。
---
- React 的 Diff 策略
	React 采用**单向递归比较**。从根节点开始，逐层对比。对于同一层的子节点，按顺序依次比较：
```tsx
// 简化的 React Diff 逻辑（TypeScript）
function diffChildren(oldVNode, newVNode) {
  // 1. 先比较相同位置的节点
  oldVNode.children.forEach((oldChild, i) => {
    const newChild = newVNode.children[i];

    // 2. key 相同或类型相同，则复用
    if (oldChild.key === newChild.key && oldChild.type === newChild.type) {
      updateNode(oldChild, newChild);
    } else {
      // 3. 否则销毁旧节点，创建新节点
      replaceNode(oldChild, newChild);
    }
  });
}
```
**特点**：递归不可中断（React 16 前），React 16 引入 Fiber 后可以切片，但比较逻辑仍是同层顺序比较。

---
- Vue 3 的 Diff 策略

Vue 3 的 Diff 比 React 更高效，主要在编译时做了优化：

1. 双端比较
	对于未标记稳定的列表节点，Vue 使用双端比较（头头、尾尾、头尾、尾头），减少节点移动：
```ts
// 简化伪代码
let oldStartIdx = 0, oldEndIdx = oldChildren.length - 1;
let newStartIdx = 0, newEndIdx = newChildren.length - 1;

while (oldStartIdx <= oldEndIdx && newStartIdx <= newEndIdx) {
  // 头头比较
  // 尾尾比较
  // 头尾比较
  // 尾头比较
}
```

2. 最长递增子序列
	对于中间未匹配的节点，Vue 3 使用**最长递增子序列**算法来最小化节点移动：
```ts
// 找出最长递增子序列，保持这些节点不动
function getSequence(arr: number[]): number[] {
  // 返回最长递增子序列的索引
}
```

3. 编译时优化（Vue 3 独有）

Vue 3 编译器在编译模板时做了大量优化：

- **静态提升**：把不变静态节点提升到渲染函数外，避免重复创建。
    
- **Patch Flag**：标记节点上动态部分（class、text、props），运行时只检查这些部分。
    
- **Block Tree**：收集动态节点到扁平数组，diff 时只遍历这个数组，跳过静态节点。
```ts
// 编译后的渲染函数带 patch flag
createElementVNode("div", {
  class: _normalizeClass({ active: _ctx.active })
}, null, 2 /* CLASS */)
// 运行时只更新 class，其余部分跳过
```
---
- `key` 的作用与常见误区

**作用**：`key` 用于识别同一层级的节点是否可复用。相同 `key` 的节点会被复用并更新，不同 `key` 的则销毁重建。

**为什么不能用 `index` 作为 key？**
```ts
// ❌ 使用 index 作为 key
{items.map((item, index) => (
  <ListItem key={index} item={item} />
))}
```

当列表头部插入新项时，所有后续项的 `index` 都变了。React 会认为所有节点的 key 都变化了，导致大量不必要的销毁重建，还可能引起状态错乱。

**正确做法**：使用稳定且唯一的标识，如 `item.id`：
```ts
// ✅ 使用稳定的唯一 id
{items.map(item => (
  <ListItem key={item.id} item={item} />
))}
```
---
- React 与 Vue 的 Diff 对比

|特性|React|Vue 3|
|---|---|---|
|**比较方式**|单向递归，按顺序比较|双端比较 + 最长递增子序列|
|**编译时优化**|较少（React Compiler 实验中）|大量（静态提升、patch flag、block tree）|
|**节点移动优化**|较简单，移动可能较多|用最长递增子序列最小化移动|
|**可中断性**|Fiber 架构支持可中断异步渲染|Vue 的渲染是同步的，但优化减少了工作量

---
### **状态管理：**

#### Context API 如何使用？

`Context API` 是 React 提供的一种**跨组件层级共享数据**的机制，避免了通过 props 逐层传递（props drilling）。它适用于全局状态，如主题、语言、用户登录信息等。类似 vue 的 provide/inject 。

---
- 核心三步骤

1. **创建 Context**：使用 `createContext` 创建上下文对象。
    
2. **提供数据**：在父组件中使用 `<Context.Provider value={...}>` 包裹子组件。
    
3. **消费数据**：在任意子组件中使用 `useContext` 获取上下文值。
---
- 示例
1. 定义 Context 和类型
```tsx
// ThemeContext.tsx
import { createContext, useContext, useState } from 'react'

type Theme = 'light' | 'dark'

interface ThemeContextType {
  theme: Theme
  toggleTheme: () => void
}

// 创建 Context（默认值可为 undefined，使用时会检查）
const ThemeContext = createContext<ThemeContextType | undefined>(undefined)

// 自定义 Hook：封装 useContext，并做空值检查
export function useTheme(): ThemeContextType {
  const context = useContext(ThemeContext)
  if (!context) {
    throw new Error('useTheme 必须在 ThemeProvider 内部使用')
  }
  return context
}

// Provider 组件
export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setTheme] = useState<Theme>('light')

  const toggleTheme = (): void => {
    setTheme(prev => (prev === 'light' ? 'dark' : 'light'))
  }

  // 使用 useMemo 保持 value 引用稳定，避免不必要的重渲染
  const value = useMemo<ThemeContextType>(() => ({ theme, toggleTheme }), [theme])

  return (
    <ThemeContext.Provider value={value}>
      {children}
    </ThemeContext.Provider>
  )
}
```

2. 在应用最外层使用 Provider
```tsx
// App.tsx
import { ThemeProvider } from './ThemeContext'

function App() {
  return (
    <ThemeProvider>
      <Header />
      <MainContent />
    </ThemeProvider>
  )
}
```

3. 在任意深层子组件中消费
```tsx
// Header.tsx
import { useTheme } from './ThemeContext'

function Header() {
  const { theme, toggleTheme } = useTheme()

  return (
    <header style={{ background: theme === 'light' ? '#fff' : '#333' }}>
      <button onClick={toggleTheme}>
        切换主题（当前：{theme}）
      </button>
    </header>
  )
}
```
---
- 常见优化：防止无谓的重新渲染
	当 Provider 的 `value` 是一个新对象时，每次 Provider 所在组件渲染，所有消费该 Context 的子组件都会重新渲染。即使数据没有实际变化。

1. 使用 `useMemo` 稳定 `value`
```tsx
const value = useMemo(() => ({ theme, toggleTheme }), [theme])
```

2. 拆分 Context
	将不同关注点拆分为独立的 Context，避免一个 Context 变化影响所有消费者。
```tsx
const ThemeContext = createContext<Theme>('light')
const UserContext = createContext<User | null>(null)
```
---
- 注意事项

- **不要在 Context 中存频繁变化的数据**：如输入框内容。Context 适合低频更新的全局数据。
    
- **默认值**：`createContext` 的默认值只在没有 Provider 时生效。
    
- **性能**：Provider value 引用变化会导致所有消费者重新渲染，因此务必用 `useMemo` 或状态提升。
    
- **与状态管理库的选择**：Context 适合简单全局状态，复杂状态可考虑 Zustand、Redux 等。
---
#### Redux 的工作原理是什么？

Redux 是一个**可预测的状态容器**，其工作原理围绕**单一数据源、状态只读、纯函数修改**三大原则展开。

---
1. 核心概念

| 概念            | 作用                               |
| ------------- | -------------------------------- |
| **Store**     | 全局唯一的状态树，保存整个应用的状态               |
| **Action**    | 描述“发生了什么”的普通对象，必须包含 `type` 字段    |
| **Reducer**   | 纯函数，接收旧 state 和 action，返回新 state |
| **Dispatch**  | 派发 action 的唯一方式                  |
| **Subscribe** | 订阅 state 变化，触发 UI 更新             |

---
2. 数据流（单向）
```
View（用户交互）
  → Dispatch(action)
    → Reducer(state, action)
      → 返回新的 state
        → Store 更新
          → 通知订阅者（React 组件重新渲染）
```
---
3. 示例
```ts
// 1. 定义 Action 类型
type Action =
  | { type: 'counter/increment' }
  | { type: 'counter/decrement' }
  | { type: 'counter/add', payload: number }

// 2. 定义 State 类型
interface CounterState {
  count: number
}

// 3. 初始 state
const initialState: CounterState = { count: 0 }

// 4. Reducer：纯函数，根据 action 返回新 state
function counterReducer(
  state: CounterState = initialState,
  action: Action
): CounterState {
  switch (action.type) {
    case 'counter/increment':
      return { ...state, count: state.count + 1 }
    case 'counter/decrement':
      return { ...state, count: state.count - 1 }
    case 'counter/add':
      return { ...state, count: state.count + action.payload }
    default:
      return state
  }
}

// 5. 创建 store（通常使用 @reduxjs/toolkit 更简洁，这里展示原理）
import { createStore, Dispatch } from 'redux'

const store = createStore(counterReducer)

// 6. 派发 action
store.dispatch({ type: 'counter/increment' })
console.log(store.getState()) // { count: 1 }

// 7. 订阅变化
const unsubscribe = store.subscribe(() => {
  console.log('State 更新了', store.getState())
})

store.dispatch({ type: 'counter/add', payload: 5 })
// 输出：State 更新了 { count: 6 }

unsubscribe()
```
---
4. 为什么 Redux 可预测？

- **单一数据源**：整个应用只有一个 store，状态集中管理。
    
- **状态只读**：只能通过 `dispatch(action)` 修改，不允许直接改 state。
    
- **纯函数 reducer**：给定相同的 state 和 action，永远返回相同的新 state，无副作用，便于测试和时间旅行调试。
---
5. 异步处理与中间件
	Reducer 是纯函数，不能处理异步。Redux 通过**中间件**（如 redux-thunk、redux-saga）在 action 到达 reducer 前拦截并处理异步逻辑。
```ts
// redux-thunk 示例：action 可以是函数
const fetchUser = (id: number) => async (dispatch: Dispatch) => {
  dispatch({ type: 'user/loading' })
  try {
    const res = await fetch(`/api/users/${id}`)
    const user = await res.json()
    dispatch({ type: 'user/success', payload: user })
  } catch {
    dispatch({ type: 'user/error' })
  }
}
```
---
6. 现代 Redux：Redux Toolkit
	实际项目中推荐使用 **Redux Toolkit (RTK)**，它简化了样板代码：
```ts
import { createSlice, configureStore } from '@reduxjs/toolkit'

const counterSlice = createSlice({
  name: 'counter',
  initialState: { count: 0 },
  reducers: {
    increment(state) { state.count++ }, // 内部使用 immer 实现可变写法
    add(state, action: PayloadAction<number>) { state.count += action.payload }
  }
})

export const { increment, add } = counterSlice.actions
export const store = configureStore({ reducer: counterSlice.reducer })
```
---

### **补充 · React 18 的自动批处理是什么？怎么强制同步一次更新？**

React 18 之前只有事件处理函数里的多次 `setState` 会合并；18 之后**所有**更新（`setTimeout`、`Promise`、原生事件回调里）都自动批处理，多次修改只渲染一次。

- 需要「立刻读到更新后的 DOM」时用 `flushSync(() => { ... })` 强制同步刷新（慎用，会破坏批处理、可能触发额外重排）。
- 反过来想让某些更新降优先级，用 `startTransition`，典型场景是搜索联想列表。

---
# 计算机网络（19）
## 经典面试题
---
### 计算机网络分层结构，各层有哪些常用协议？【高频】

- OSI 七层模型与常用协议

| 层级  | 名称    | 功能                 | 常用协议/标准                           |
| --- | ----- | ------------------ | --------------------------------- |
| 7   | 应用层   | 为应用程序提供网络服务        | HTTP、HTTPS、FTP、SMTP、DNS、WebSocket |
| 6   | 表示层   | 数据格式化、加密、压缩        | TLS/SSL（属于表示层的一部分）、JPEG、ASCII     |
| 5   | 会话层   | 建立、管理、终止会话         | RPC、NetBIOS                       |
| 4   | 传输层   | 端到端传输、差错控制、流量控制    | TCP、UDP                           |
| 3   | 网络层   | 逻辑寻址、路由选择          | IP、ICMP、ARP、RIP、OSPF、BGP          |
| 2   | 数据链路层 | 物理寻址（MAC）、成帧、差错校验  | Ethernet（以太网）、PPP、HDLC、交换机        |
| 1   | 物理层   | 定义物理设备接口、电气特性、比特传输 | RS-232、RJ45、光纤、集线器                |

---
- TCP/IP 四层模型与常用协议

| 层级    | 对应 OSI      | 功能        | 常用协议                                         |
| ----- | ----------- | --------- | -------------------------------------------- |
| 应用层   | 应用层+表示层+会话层 | 面向用户的应用服务 | HTTP、HTTPS、FTP、DNS、SMTP、Telnet、SSH、WebSocket |
| 传输层   | 传输层         | 端到端通信     | TCP、UDP                                      |
| 网络层   | 网络层         | 路由与逻辑寻址   | IP（IPv4/IPv6）、ICMP、ARP、RARP、路由协议             |
| 网络接口层 | 数据链路层+物理层   | 物理网络传输    | Ethernet、Wi-Fi、PPP、帧中继                       |

---
- 前端重点

- **应用层**：HTTP/HTTPS 的请求/响应机制、状态码、缓存、Cookie、WebSocket 等。
    
- **传输层**：TCP 的三次握手四次挥手、UDP 的特点、TCP 与 UDP 区别。
    
- **网络层**：IP 地址、DNS 解析过程（DNS 属于应用层，但涉及 IP）。
    
- **TLS/SSL**：HTTPS 的加密握手流程，常在前端性能与安全中涉及。
---
### TCP 和 UDP 协议的区别？如何选择应用哪个协议？【高频】

**一句话总结**：需要可靠、有序传输就选 TCP；需要高速、低延迟、可容忍少量丢失就选 UDP。

---
- TCP 和 UDP 的区别

| 对比维度          | TCP                   | UDP                 |
| ------------- | --------------------- | ------------------- |
| **连接性**       | 面向连接（先建立连接，再通信）       | 无连接（直接发送数据报）        |
| **可靠性**       | 可靠：数据无差错、不丢失、不重复、按序到达 | 不可靠：不保证数据到达，可能丢失、乱序 |
| **传输形式**      | 字节流（Stream）           | 数据报（Datagram）       |
| **流量控制/拥塞控制** | 有（滑动窗口、慢启动、拥塞避免等）     | 无                   |
| **头部开销**      | 较大（至少 20 字节）          | 较小（8 字节）            |
| **传输效率**      | 相对较慢（需确认、重传）          | 快，开销小               |
| **双工性**       | 全双工                   | 全双工                 |
| **应用场景**      | 需要可靠传输的场景             | 对速度要求高、容忍少量丢失的场景    |

---
- 使用场景：

| 应用场景                     | 使用协议 | 选择原因                   |
| ------------------------ | ---- | ---------------------- |
| **网页/接口请求**（HTTP/HTTPS）  | TCP  | 数据必须完整、准确，不能丢失         |
| **文件传输**（FTP）            | TCP  | 文件内容要求绝对可靠，不能有差错       |
| **邮件收发**（SMTP/POP3/IMAP） | TCP  | 邮件正文和附件必须完整到达          |
| **远程登录**（SSH/Telnet）     | TCP  | 命令输入和输出需要有序、无误         |
| **音视频通话/直播**（WebRTC等）    | UDP  | 低延迟优先，少量丢包可接受，重传反而导致卡顿 |
| **域名查询**（DNS）            | UDP  | 请求包小，快速响应，丢失可简单重试      |
| **在线游戏**（实时对战）           | UDP  | 实时性优先，重传造成延迟影响体验       |
| **局域网自动获取IP**（DHCP）      | UDP  | 广播请求，无需建立连接，快速分配       |

**前端相关补充**：HTTP/3 使用基于 UDP 的 QUIC 协议，以解决 TCP 队头阻塞等问题，提升网页加载性能。WebRTC 使用 UDP 传输音视频流。

---
### TCP 为什么需要三次握手和四次挥手？为什么不是两次握手、四次握手？为什么不是三次挥手？【高频】

- TCP 三次握手的原因

三次握手的核心目标是 **确认双方的收发能力**，并**同步初始序列号**。

| 握手次数 | 方向        | 作用                                |
| ---- | --------- | --------------------------------- |
| 第一次  | 客户端 → 服务端 | 客户端发送 SYN，表明“我要连你，我的初始序列号是 X”     |
| 第二次  | 服务端 → 客户端 | 服务端回复 SYN+ACK，表明“我收到了，我的初始序列号是 Y” |
| 第三次  | 客户端 → 服务端 | 客户端回复 ACK，表明“我也收到了，开始传数据吧”        |

---
- **为什么不是两次握手？**

两次握手只能确认客户端的发送能力和服务端的接收能力，但服务端无法确认自己的发送能力是否正常。如果只有两次，服务端在第二次发送 SYN+ACK 后就认为连接已建立，但客户端可能并没有收到，或者客户端的 ACK 丢失了。这样服务端就会在客户端未就绪时发送数据，造成资源浪费。

---
- **为什么不是四次握手？**

三次已经完成了“双方确认”的目标。第三次的 ACK 是对第二次 SYN 的确认，客户端发出后，双方都确认了自己的发送和接收能力。第四次是多余的，只会增加延迟。

---
- TCP 四次挥手的原因

四次挥手的目标是 **双向关闭** 一个全双工的 TCP 连接。因为 TCP 连接是双向的，每个方向都需要独立关闭。

|挥手次数|方向|作用|
|---|---|---|
|第一次|主动方 → 被动方|发送 FIN，表示“我没有数据要发了，我要关闭”|
|第二次|被动方 → 主动方|回复 ACK，表示“我知道你要关了”|
|第三次|被动方 → 主动方|发送 FIN，表示“我也没有数据要发了，我也要关闭”|
|第四次|主动方 → 被动方|回复 ACK，表示“好的，关闭吧”|

---
- **为什么不是三次挥手？**

因为 TCP 是全双工的，主动方关闭发送方向后，被动方可能还有数据要发送，不能立刻关闭。所以被动方的 ACK 和 FIN 通常不能合并。只有在被动方也没有数据要发时，ACK 和 FIN 才可能在同一个包中发送（这时三次挥手也可能发生，但标准模型是四次）。

---
- **为什么不是三次挥手？** 核心在于 **被动方需要时间处理剩余数据**，所以 ACK 和 FIN 分离。三次挥手只在特殊情况（被动方无数据要发且允许延迟确认）下才可能发生，但标准设计按四次挥手考虑。
---
### TCP 滑动窗口和拥塞控制机制

TCP 通过**滑动窗口**实现流量控制，通过**拥塞控制**避免网络拥塞。两者共同决定发送方的发送速率。

---
- 滑动窗口（流量控制）

1. 作用
	解决**发送方速度过快导致接收方缓冲区溢出**的问题。接收方通过 TCP 报文头中的“窗口大小”字段告知发送方自己还能接收多少数据，发送方据此调整发送量。

---
2. 工作原理
- 发送方维护一个**发送窗口**，窗口大小由接收方通告的 `rwnd`（接收窗口）决定。
    
- 窗口内的数据可以连续发送，无需等待确认。
    
- 每收到一个 ACK，窗口向前滑动，继续发送后续数据。
    
- 窗口大小动态变化：接收方根据自身缓冲区剩余空间调整 `rwnd`。
    

---
**示例（简化）**：
```
发送方窗口 [1,2,3,4,5] → 发送 1,2,3
收到 ACK 2 → 窗口滑动为 [3,4,5,6,7]，继续发送 4,5
```

**关键点**：滑动窗口实现的是**流量控制**，防止接收方过载。

---
- 拥塞控制

1. 作用
	解决**网络中路由器缓存溢出、整体网络过载**的问题。拥塞控制是全局性的，发送方通过探测网络状况调整发送速率。

---
2. 四个核心算法

|算法|阶段|行为|
|---|---|---|
|**慢启动**|连接建立初期|`cwnd` 从 1 开始，每收到一个 ACK 指数增长（×2），直到达到慢启动阈值 `ssthresh`|
|**拥塞避免**|`cwnd >= ssthresh` 后|`cwnd` 线性增长（每个 RTT +1），避免过快增长|
|**快重传**|收到 3 个重复 ACK|立即重传丢失的报文段，不等待超时|
|**快恢复**|快重传之后|将 `ssthresh` 设为当前 `cwnd/2`，`cwnd` 设为 `ssthresh`，进入拥塞避免阶段|

**拥塞窗口 `cwnd`** 是发送方根据网络状况自行维护的变量。

---
- 滑动窗口与拥塞控制的区别与联系

|对比|滑动窗口|拥塞控制|
|---|---|---|
|**目的**|端到端**流量控制**，保护接收方|全局**拥塞控制**，保护网络|
|**依据**|接收方通告的 `rwnd`|发送方探测的 `cwnd`|
|**控制范围**|单个连接|整个网络|
|**实现位置**|接收方 → 发送方|发送方自身算法|

**发送方实际窗口大小** = `min(rwnd, cwnd)`。发送方取两者较小值，既保证接收方不被淹没，也避免网络拥塞。

---
### TCP 如何保证可靠性？

TCP 通过一系列机制保证数据**无差错、不丢失、不重复、按序到达**，核心可以概括为以下几点：

**1. 序列号与确认应答**  
每个字节都有唯一序列号，接收方收到数据后返回 ACK，告诉发送方“我已按序收到第 N 字节之前的所有数据”。发送方只有收到 ACK 才认为数据送达，否则会重传。这是所有可靠机制的基础。

**2. 超时重传与快速重传**  
发送方为未确认报文段设置定时器，超时未收到 ACK 就重传，超时间隔指数退避。如果收到 3 个冗余 ACK，说明后续报文可能丢失，会触发快速重传，不等超时立即重传丢失的报文段。

**3. 数据分片、按序到达与去重**  
应用层数据被切成报文段发送，接收方根据序列号重新排序，保证按序交付。重复的报文段会被丢弃，避免重复交付。现代 TCP 实现通常会缓存乱序到达的报文段，等缺失部分到达后再一起提交，因此更像是滑动窗口和选择重传的混合体。

**4. 流量控制（滑动窗口）**  
接收方通过窗口大小 `rwnd` 告知发送方自己还能接收多少数据，防止发送过快导致接收方缓冲区溢出。发送方据此动态调整发送窗口。

**5. 拥塞控制**  
发送方通过慢启动、拥塞避免、快重传、快恢复等算法动态调整拥塞窗口 `cwnd`，避免网络过载。实际发送窗口取 `min(rwnd, cwnd)`，既保护接收方也保护网络。

**6. 校验和**  
TCP 报文头和数据都计算校验和，接收方验证，出错则丢弃并要求重传。

**7. 连接管理**  
三次握手建立连接、四次挥手断开连接，确保双方收发能力正常、数据发送完毕后再释放资源。

---
### HTTP 协议常用状态码和含义

状态码的类别：

|        |                         |               |
| ------ | ----------------------- | ------------- |
| **类别** | **原因**                  | **描述**        |
| 1xx    | Informational(信息性状态码)   | 接受的请求正在处理     |
| 2xx    | Success(成功状态码)          | 请求正常处理完毕      |
| 3xx    | Redirection(重定向状态码)     | 需要进行附加操作一完成请求 |
| 4xx    | Client Error (客户端错误状态码) | 服务器无法处理请求     |
| 5xx    | Server Error(服务器错误状态码)  | 服务器处理请求出错     |

---
2xx 成功

|状态码|含义|前端常见场景|
|---|---|---|
|**200 OK**|请求成功，返回正常数据|普通接口请求成功、页面加载成功|
|**201 Created**|资源创建成功|POST 提交表单后，后端返回新建的资源信息|
|**204 No Content**|请求成功，但无返回内容|预检请求（OPTIONS）的响应、删除操作成功后不返回数据|

3xx 重定向与缓存

|状态码|含义|前端常见场景|
|---|---|---|
|**301 Moved Permanently**|永久重定向|网站换域名、HTTP 强制跳 HTTPS|
|**302 Found**|临时重定向|未登录时重定向到登录页、活动页临时跳转|
|**304 Not Modified**|资源未修改，使用本地缓存|**协商缓存命中**，浏览器直接读缓存，不下载资源|

> **304 是前端性能优化的重点**，配合 `ETag` / `Last-Modified` 使用，能显著减少带宽和加载时间。

4xx 客户端错误

|状态码|含义|前端常见场景|
|---|---|---|
|**400 Bad Request**|请求参数有误|前端传了错误格式的数据，后端无法解析|
|**401 Unauthorized**|未认证（未登录）|token 过期或未携带 token，需要跳转登录|
|**403 Forbidden**|已认证但无权限|普通用户访问管理员接口，被拒绝|
|**404 Not Found**|请求的资源不存在|接口路径写错、页面路由不存在|
|**405 Method Not Allowed**|请求方法不被允许|用 GET 请求了一个只接受 POST 的接口|

5xx 服务端错误

| 状态码                           | 含义      | 前端常见场景                    |
| ----------------------------- | ------- | ------------------------- |
| **500 Internal Server Error** | 服务器内部错误 | 后端代码抛异常，未正确处理             |
| **502 Bad Gateway**           | 网关错误    | Nginx 无法连接到后端服务（后端挂了或没启动） |
| **503 Service Unavailable**   | 服务暂不可用  | 服务器过载、正在维护、限流             |

---
### HTTP 和 HTTPS 协议的区别？【高频】

**一句话总结**：HTTPS = HTTP + TLS/SSL，在 HTTP 和 TCP 之间加了一层加密和身份验证，解决了 HTTP 明文传输的安全问题。

| 对比维度       | HTTP            | HTTPS                              |
| ---------- | --------------- | ---------------------------------- |
| **安全性**    | 明文传输，可被窃听、篡改、伪造 | 加密传输，防窃听、防篡改、身份验证                  |
| **默认端口**   | 80              | 443                                |
| **URL 前缀** | `http://`       | `https://`                         |
| **证书**     | 不需要             | 需要 CA 颁发的数字证书                      |
| **加密机制**   | 无               | 非对称加密协商密钥 + 对称加密传输数据               |
| **握手过程**   | 仅 TCP 三次握手      | TCP 三次握手 + TLS 握手（1-RTT 或 2-RTT）   |
| **性能**     | 稍快（无加密开销）       | 略慢（有 TLS 握手和加解密开销），但 TLS 1.3 已大幅优化 |
| **SEO**    | 搜索引擎可能降权        | 搜索引擎优先收录，浏览器标记为安全                  |
| **浏览器表现**  | 可能提示“不安全”       | 显示锁图标，安全标识                         |

---
详细说明：

1. **加密与身份验证**
    
    - HTTP 传输的内容（如密码、Cookie、表单数据）都是明文，中间人可轻易截获。
        
    - HTTPS 通过 TLS 握手：先用非对称加密验证服务器证书并协商出会话密钥，之后用对称加密传输数据，兼顾安全与性能。
        
2. **证书机制**
    
    - HTTPS 依赖 CA（证书颁发机构）签发的数字证书，证明服务器身份。浏览器内置 CA 公钥，可验证证书合法性。
        
3. **性能影响**
    
    - HTTPS 增加了 TLS 握手和加解密开销，但 TLS 1.3 只需要 1-RTT，且支持会话恢复，实际性能差距很小。HTTP/2、HTTP/3 也通常基于 HTTPS。
        
4. **使用建议**
    
    - 现代 Web 应用应默认使用 HTTPS。Let's Encrypt 等免费证书已普及，部署成本很低。
        
    - 涉及登录、支付、隐私数据的场景必须使用 HTTPS。
---
### HTTPS 的原理、请求流程？

原理：

HTTPS 通过三个关键技术保证安全：

|技术|作用|实现方式|
|---|---|---|
|**非对称加密**|安全地协商出会话密钥|RSA、ECDHE|
|**对称加密**|加密实际传输的数据|AES、ChaCha20|
|**数字证书**|验证服务器身份|CA 颁发，浏览器内置 CA 公钥|

**为什么不全用非对称加密？** 非对称加密计算开销大，不适合加密大量数据。所以只用它来安全地交换一个临时的对称密钥，后续通信用对称加密，兼顾安全与性能。

---
请求流程：

 第一步：客户端 → 服务器

客户端向服务器发起请求，发送以下内容：

- **使用的协议版本号**（如 TLS 1.3）
    
- **客户端生成的随机数 1**（`random_C`）
    
- **客户端支持的加密套件列表**（如 `TLS_AES_128_GCM_SHA256`）
    
- **客户端的 DH 公钥**（`A`）


 第二步：服务器 → 客户端

服务器收到请求后，确认双方使用的加密方法，并发送以下内容：

- **确认使用的加密套件**（从客户端列表里选一个）
    
- **服务器生成的随机数 2**（`random_S`）
    
- **服务器的 DH 公钥**（`B`）
    
- **服务器的数字证书**（包含服务器长期公钥，用于验证身份）
    
- **Finished 消息**：服务器用自己已经算出的会话密钥，对之前所有握手数据做一个签名，发给客户端验证


第三步：客户端 → 服务器

客户端收到后，做以下操作：

1. **验证服务器证书**：用内置的 CA 公钥验证证书是否有效（是不是真服务器）。
    
2. **验证 Finished 消息**：客户端用自己也算出的会话密钥，验证服务器发来的 Finished 签名是否匹配。
    
3. 验证通过后，客户端发送：
    
    - **Finished 消息**：客户端用会话密钥对之前所有握手数据做签名，发给服务器验证。
---
**会话密钥的生成**：

- 双方通过 ECDHE 密钥交换，各自用“自己的私钥 + 对方的公钥”计算出相同的共享密钥。
    
- 再混合两个随机数，通过 HKDF 派生出最终的会话密钥。
    
- 每次握手都临时生成 DH 密钥对，保证**前向安全性**——即使服务器私钥泄露，也无法解密历史通信。
---
数字证书如何验证身份？

- 服务器证书由 **CA（证书颁发机构）** 用其私钥签名。
    
- 浏览器内置了权威 CA 的公钥，用公钥验证证书签名。
    
- 证书中包含服务器公钥、域名、有效期等信息。
    
- 如果证书无效（自签名、过期、域名不匹配），浏览器会发出安全警告。
---
### HTTP 2 为什么快？

1. 多路复用：解决队头阻塞

**HTTP/1.1 的问题**：一个 TCP 连接同时只能处理一个请求，前一个请求没响应完，后面的请求只能排队等待。浏览器通常对同一域名限制 6 个并发连接，超过就得排队。

**HTTP/2 的方案**：在同一个 TCP 连接上，可以**并行交错地发送多个请求和响应**，每个请求/响应被拆分成独立的“帧”，带上流 ID 标识归属。接收方根据流 ID 重新组装，互不阻塞。

```
HTTP/1.1：请求1 ──等待──▶ 请求2 ──等待──▶ 请求3
HTTP/2：  请求1/2/3 同时并行传输，互不影响
```

**效果**：不再需要域名分片、雪碧图、资源合并等 HTTP/1.1 时代的优化手段。

---
2. 头部压缩：减少重复开销

**HTTP/1.1 的问题**：每次请求都要携带完整的头部（Cookie、User-Agent 等），动辄几百字节到几 KB，且大量重复。

**HTTP/2 的方案**：使用 **HPACK 算法**压缩头部：

- 维护一张静态表（常见头部字段）和动态表（本次连接中出现过的头部）。
    
- 重复的头部只需发送索引号，而不是完整字符串。

**效果**：头部体积大幅减少，尤其对移动端弱网环境提升明显。

---
3. 二进制分帧：解析更高效

**HTTP/1.1**：文本协议，解析需要处理换行、空格、大小写等，容易出错且效率低。

**HTTP/2**：二进制协议，所有数据被拆分为帧（Frame），每个帧有固定格式。解析更快、更紧凑、不易歧义。

---
4. 服务器推送：提前发送资源

**HTTP/1.1**：浏览器解析 HTML 后，才知道要请求 CSS、JS，只能串行发现。

**HTTP/2**：服务器可以**主动推送**客户端即将需要的资源，比如在返回 HTML 时一并推送 CSS 和 JS，减少往返延迟。

> 不过服务器推送在实际中效果有限（可能推送已缓存的资源），HTTP/3 已不再强调这个特性。

---
5. 请求优先级

HTTP/2 允许给每个流设置优先级，让关键资源（如 CSS、首屏 JS）优先传输，非关键资源（如底部图片）延后。

---
总结：

|机制|解决的问题|
|---|---|
|**多路复用**|HTTP/1.1 的队头阻塞，一个连接只能串行处理请求|
|**头部压缩**|重复头部带来的带宽浪费|
|**二进制分帧**|文本协议解析效率低、易出错|
|**服务器推送**|减少资源发现的往返延迟|
|**请求优先级**|关键资源优先加载|

**一句话总结**：HTTP/2 通过多路复用解决了 HTTP/1.1 的队头阻塞，通过头部压缩减少了重复开销，通过二进制分帧提升了传输效率，整体上让页面加载更快、更高效。

---
### HTTP 的短连接和长连接，以及如何选择？

**短连接**：每次 HTTP 请求都要先建立 TCP 连接（三次握手），请求-响应完成后立即断开（四次挥手）。下一次请求重新建立连接。  
**长连接**：一个 TCP 连接建立后，可以连续发送多个 HTTP 请求和响应，直到空闲超时或主动关闭才断开。

| 对比维度      | 短连接              | 长连接                                   |
| --------- | ---------------- | ------------------------------------- |
| **连接建立**  | 每次请求都需三次握手       | 一次握手，多次复用                             |
| **性能开销**  | 高（频繁握手挥手）        | 低（减少握手挥手次数）                           |
| **服务器资源** | 连接快速释放，但并发高时压力大  | 连接保持，占用内存和端口，需管理超时                    |
| **默认行为**  | HTTP/1.0 默认      | HTTP/1.1 默认（`Connection: keep-alive`） |
| **适用场景**  | 请求频率低、并发量小、一次性交互 | 请求频繁、需要连续交互、现代 Web 应用                 |

---
如何选择：

- **现代 Web 开发默认使用长连接**。HTTP/1.1 默认开启 `keep-alive`，浏览器和服务器都会复用 TCP 连接，减少握手开销。
    
- **HTTP/2 和 HTTP/3 更是基于长连接**：HTTP/2 在单个长连接上多路复用，HTTP/3 基于 QUIC 也是长连接，进一步优化了传输效率。
    
- **短连接仅在极少数场景下使用**：例如 HTTP/1.0 旧系统、某些一次性 API 调用、或服务器为了快速释放资源而主动关闭。但现代项目中基本不需要手动选择短连接。
    
- **长连接需要注意**：服务器需要设置合理的空闲超时时间，避免大量空闲连接耗尽资源；客户端也可能限制并发连接数。HTTP/1.1 长连接仍有队头阻塞问题，HTTP/2 多路复用解决了这个问题。
---
### POST 和 GET 请求的区别【高频】

| 对比维度        | GET                                             | POST                                                                                  |
| ----------- | ----------------------------------------------- | ------------------------------------------------------------------------------------- |
| **语义**      | 获取资源（查询）                                        | 提交数据（创建/修改）                                                                           |
| **参数位置**    | 放在 URL 查询字符串中（`?key=value`）                     | 放在请求体（body）中                                                                          |
| **参数长度限制**  | 受 URL 长度限制（浏览器和服务器不同，通常 2KB~8KB）                | 理论上无限制，受服务器配置限制                                                                       |
| **安全性**     | 参数暴露在 URL 中，可被浏览器历史、日志、代理记录                     | 参数在请求体中，相对隐蔽，但仍是明文（HTTPS 下加密）                                                         |
| **幂等性**     | 幂等：多次请求结果相同，不应改变服务器状态                           | 非幂等：多次请求可能产生不同结果（如重复提交订单）                                                             |
| **缓存**      | 可被浏览器主动缓存                                       | 默认不缓存，除非显式设置                                                                          |
| **书签/历史**   | 可被收藏为书签，保留在浏览器历史中                               | 不能被收藏，不会保留历史                                                                          |
| **编码类型**    | 仅支持 URL 编码（`application/x-www-form-urlencoded`） | 支持多种编码：`application/x-www-form-urlencoded`、`multipart/form-data`、`application/json` 等 |
| **TCP 数据包** | 通常一个 TCP 包发送完毕（header 和 data 一起）                | 可能分为两个 TCP 包：先发 header，再发 body（取决于浏览器和服务器）                                            |
| **典型场景**    | 搜索、分页、获取列表                                      | 登录、注册、提交表单、上传文件                                                                       |

---
常见误区

- **“GET 只能传少量数据，POST 可以传大量数据”**：HTTP 规范并未限制长度，限制来自浏览器和服务器。POST 也不是无限大，服务器有 body 大小限制。
    
- **“POST 比 GET 安全”**：两者在 HTTP 下都是明文，HTTPS 下都加密。GET 参数会出现在 URL 中，更容易被日志记录，但安全性不取决于方法，而取决于是否使用 HTTPS。
    
- **“GET 只能用于获取，POST 只能用于提交”**：这是语义约定，技术上可以用 GET 做提交，但不推荐，因为违反幂等性，可能导致缓存、爬虫等误操作。
---
### 浏览器中输入URL 返回页面的过程？（包括 DNS 解析过程）【高频】


1. **解析URL**：首先会对 URL 进行解析，分析所需要使用的传输协议和请求的资源路径。
2. **缓存判断**：然后进行缓存判断。如果请求的资源在缓存里并且没有失效，那么就直接使用，否则向服务器发起新的请求。这里有**强缓存和协商缓存**的区别①。
3. **DNS解析**：下一步首先需要获取的是输入的 URL 中的域名的 IP 地址，首先会判断本地是否有该域名的 IP 地址的缓存，如果有则使用，如果没有则向本地 DNS 服务器发起请求。本地 DNS 服务器也会先检查是否存在缓存，如果没有就会先向根域名服务器发起请求，获得负责的顶级域名服务器的地址后，再向顶级域名服务器请求，然后获得负责的权威域名服务器的地址后，再向权威域名服务器发起请求，最终获得域名的 IP 地址后，本地 DNS 服务器再将这个 IP 地址返回给请求的用户。
4. **获取MAC地址**：浏览器得到 IP 地址后，通过 APR 协议获取到目的主机的 MAC 地址。
5. **TCP 连接**：然后是TCP连接。通过三次握手四次挥手进行数据传输连接管理②。
6. **HTTPS握手**：如果使用的是 HTTPS 协议，在通信前还存在 TLS 握手的过程③。
7. **浏览器解析**： 浏览器拿到 HTML 之后是**边下载边解析**的。首先会根据 html 文件构建 DOM 树。同时遇到 CSS 会构建 CSSOM 树，CSS 不会阻塞 DOM 解析但会**阻塞页面渲染**。`script` 标签默认会**阻塞 DOM 解析**，所以通常要把脚本放底部，或者用 `async`、`defer` 来控制加载和执行时机④。
8. **渲染阶段**：DOM 和 CSSOM 合并成渲染树，然后经历**布局、绘制**，最后由合成线程把页面显示出来。
---
### Cookie 和 Session 的区别？

**一句话总结**：Cookie 是存储在**客户端浏览器**的小型数据，Session 是存储在**服务器端**的会话数据。Session 通常依赖 Cookie 来传递 Session ID，从而识别用户身份。

| -              - |                                |                                    |
| ---------------- | ------------------------------ | ---------------------------------- |
| 对比维度             | Cookie                         | Session                            |
| **存储位置**         | 客户端浏览器                         | 服务器（内存、文件、数据库、Redis 等）             |
| **安全性**          | 较低，可被用户查看、篡改                   | 较高，数据在服务端，客户端只持有 Session ID        |
| **存储容量**         | 单个 Cookie 约 4KB，每个域名数量有限       | 理论上无限制，取决于服务器配置                    |
| **生命周期**         | 可设置过期时间，关闭浏览器后可能失效             | 通常由服务器控制，可设置超时时间，默认浏览器关闭后失效（取决于配置） |
| **跨域支持**         | 受同源策略限制，可通过 `Domain`、`Path` 控制 | 依赖 Cookie 传递 Session ID，跨域需要额外配置   |
| **性能影响**         | 每次请求自动携带，增加带宽                  | 只在服务端读取，不增加请求体积                    |
| **典型用途**         | 记住登录状态、主题偏好、跟踪用户行为             | 保存用户登录状态、购物车、权限信息                  |

---
工作原理：

1. 用户登录成功后，服务器创建 Session，保存用户信息，并生成唯一的 Session ID。
    
2. 服务器通过 `Set-Cookie` 响应头，把 Session ID 写入客户端 Cookie。
    
3. 之后每次请求，浏览器自动在 Cookie 中带上 Session ID。
    
4. 服务器根据 Session ID 找到对应的 Session 数据，识别用户身份。
---
安全性对比

- **Cookie**：容易被 XSS 攻击窃取，可通过设置 `HttpOnly` 防止 JS 读取，设置 `Secure` 仅 HTTPS 传输，设置 `SameSite` 防止 CSRF。
    
- **Session**：Session ID 若被窃取，攻击者可冒充用户。因此 Session ID 也应通过 HTTPS 传输，并设置合理的过期时间。
---
### 现代趋势：Token / JWT

现在很多前后端分离项目使用 **Token（如 JWT）** 替代 Session。Token 由服务器签名，存储在客户端（LocalStorage 或 Cookie），服务器无需保存会话状态，更适合分布式和跨域场景。但 Token 也有无法主动失效、体积较大等问题。

---

### **补充 · 强缓存和协商缓存怎么配合？`Cache-Control` 常见值**

- **强缓存**：命中就完全不发请求。`Cache-Control: max-age=31536000, immutable` 给带 hash 的静态资源（文件名变了 URL 才变，所以能缓存一年）。
- **协商缓存**：带 `If-None-Match`（对 ETag）或 `If-Modified-Since`（对 Last-Modified）去问，没变回 `304`（无 body，但仍有往返）。
- **HTML 入口**：`no-cache`（可以存，但每次必须验证），保证发版后能拿到新的资源引用。

标准组合：**HTML 必须验证 + 静态资源 hash 命名 + 一年 immutable**。发版只换 HTML，用户就能拿到全套新资源。

---
### **补充 · CORS 的预检请求什么时候发？简单请求的条件是什么？**

满足全部条件才是**简单请求**（不预检）：方法是 `GET` / `HEAD` / `POST`；头只允许 `Accept`、`Accept-Language`、`Content-Language`、`Content-Type`，且 `Content-Type` 只能是 `text/plain`、`multipart/form-data`、`application/x-www-form-urlencoded`。

一旦出现自定义头（如 `Authorization`）、`application/json`、或 `PUT` / `DELETE`，浏览器先发 `OPTIONS` 预检，服务端要用 `Access-Control-Allow-Headers` / `-Methods` 放行，也可用 `Access-Control-Max-Age` 缓存预检结果。

关键认知：**CORS 是浏览器的限制，不是服务器的**。请求其实发出去了，只是响应被浏览器拦下不给 JS 读。跨域带 Cookie 要三件事同时满足：前端 `credentials: 'include'`、服务端 `Allow-Credentials: true`、`Allow-Origin` 不能是 `*`。

---
### **补充 · Cookie 的 `SameSite` 三个值是干什么的？**

- `Strict`：任何跨站请求都不带（最安全，但从外站进来会显示未登录）。
- `Lax`（现代浏览器默认）：跨站的**顶级导航 GET** 会带，`POST`、`iframe`、`fetch` 不带。
- `None`：跨站也带，但**必须同时 `Secure`**（只能走 HTTPS）。

它防的是 CSRF：攻击者从别的站发起带 cookie 的请求，`Lax` / `Strict` 下这个 cookie 带不过去。配套：`HttpOnly` 防 XSS 偷读，`Secure` 防明文。

---
### **补充 · HTTP/3 和 QUIC 解决了什么问题？**

HTTP/2 已经做了「一条连接上多路复用」，但它跑在 TCP 上，于是继承 TCP 的两个毛病：**队头阻塞**（丢一个包，后面的流全等重传）和**握手慢**（TCP 三次握手 + TLS 握手）。

QUIC 跑在 **UDP** 上，把可靠传输、流控、多路复用全放到用户态：每条流独立重传（消除跨流队头阻塞），TLS 1.3 融进握手（首连 1 RTT，重连 0 RTT）。代价是 UDP 在部分网络被限速或拦截，所以现实是「HTTP/3 优先，失败回退 HTTP/2」。

---
### **补充 · 线上「接口慢」，前端按什么顺序排查？**

先判断慢在哪一段，别一上来就怀疑后端：

1. **DNS**：`domainLookupEnd - domainLookupStart`。
2. **TCP / TLS**：`connectEnd - connectStart`、`secureConnectionStart`，慢说明握手多、连接没复用。
3. **TTFB**：`responseStart - requestStart` —— **这一段慢就是服务端处理慢**。
4. **下载**：`responseEnd - responseStart`，查 body 大小、有没有 `gzip` / `br`、有没有重复请求。
5. **渲染**：请求完了还卡，是 JS 解析执行或布局问题，去 Performance 看长任务。

一句话：Network 面板里每一行都能拆成这五段，先定位再优化。

---
# 浏览器与性能（4）

> 这一章是从**你的简历反推**出来的：项目区块第 1 条就是性能优化，面试官一定会顺着它往下问「你怎么衡量的」「指标是什么」。答不出 LCP / CLS / INP，前面那串数字就白写了。

### 从拿到 HTML 到看见第一帧，浏览器做了哪几步？

1. **解析 HTML → DOM 树**（遇到 `<script>` 会阻塞解析，除非 `defer` / `async`）。
2. **解析 CSS → CSSOM**（CSS 是阻塞渲染的，所以关键样式要内联或预加载）。
3. **DOM + CSSOM → 渲染树**（只包含可见节点，`display:none` 的不会进来）。
4. **布局（Layout / Reflow）**：算出每个盒子的位置和大小。
5. **分层 → 绘制（Paint）**：把每个层画成位图。
6. **合成（Composite）**：GPU 把各层拼成一帧。

能跳过的步骤决定了优化手段：只改 `transform` / `opacity` 可以停在**合成**这一步，不触发布局和重绘 —— 这就是动画要用它们的原因。

### 重排（Reflow）和重绘（Repaint）有什么区别？怎么减少？

- **重排**：几何属性变了（宽高、位置、字体大小、增删节点）→ 要重新算布局 → 代价最大。
- **重绘**：只有颜色/背景/阴影变了 → 布局没变，只重画 → 比重排便宜。

减少手段：① 批量改样式（改 `class` 而不是逐条改 `style`）；② **读写分离**，别在循环里「读 `offsetHeight` → 写 → 再读」，那会强制同步布局（layout thrashing）；③ 动画用 `transform` / `opacity`，必要时 `will-change`（但会多占内存，别滥用）；④ 离屏节点先 `display:none` 或 `DocumentFragment` 一次性插入；⑤ 长列表用虚拟滚动而不是堆 DOM。

### LCP、CLS、INP 分别量什么？怎么优化？

| 指标 | 量什么 | 优化手段 |
| --- | --- | --- |
| **LCP** | 视口内最大元素出现的时间 | 图片：`srcset` + `sizes` 选合适尺寸、`preload`、`fetchpriority="high"`、别用懒加载首屏图；字体：`font-display: swap`；HTML 层面减少阻塞 |
| **CLS** | 布局意外偏移的总和 | 图片/iframe 写死宽高；广告位和骨架屏预留空间；字体切换时用 `size-adjust`；别在已有内容上方插入元素 |
| **INP** | 用户交互到下一帧响应的延迟 | 拆长任务（`setTimeout` / `requestIdleCallback` / `isInputPending`）；减少同步大计算；事件处理里先给视觉反馈再干活 |

口径提醒：LCP 分四段——TTFB、资源加载延迟、资源加载时长、元素渲染延迟。**先看是哪一段慢**，再决定优化什么；不分段就谈优化，是碰运气。

### 页面卡顿怎么定位？

打开 Performance 录制，看**主线程**那条：单个任务超过 **50ms** 就是长任务，火焰图上是一根很长的黄条。往下看是谁占的：JS 执行、样式计算、布局还是绘制。再对症：JS 拆任务、布局合并读写、绘制降级别的层。配合 `PerformanceObserver` 可以在线上采 `longtask` 和 Web Vitals，而不是只在本地测。

# CSS（3）

### BFC 是什么？能解决哪几个问题？

BFC（块级格式化上下文）是一个**独立的布局区域**，里面的元素怎么排都不影响外面。

触发方式（常用）：`overflow` 非 `visible`、`display: flow-root`（最干净）、`display: flex/inline-flex/grid` 的子项、`position: absolute/fixed`、`float` 非 `none`。

能解决的四个典型问题：① 子元素 `margin` 和父元素塌陷（加 `flow-root` 隔离）；② 浮动导致父元素高度塌陷（BFC 会包住浮动）；③ 两栏布局时右侧不环绕浮动元素（右侧自己成 BFC）；④ 防止相邻兄弟 `margin` 合并（各自成 BFC）。

### 层叠上下文是什么？为什么 `z-index` 有时不生效？

层叠上下文是**一个独立的叠放层级组**，组内的 `z-index` 只跟同组兄弟比，永远压不过父级组外面的元素。

触发：`position` 非 `static` 且有 `z-index` 不是 `auto`、`opacity < 1`、`transform` / `filter` / `perspective` 非 `none`、`will-change` 指定这些属性、`isolation: isolate`、`flex`/`grid` 子项带 `z-index`。

所以「`z-index: 9999` 还是不显示」的经典原因是：它被一个**带 `transform` 的祖先**圈进了新上下文，外面有个 `z-index: 2` 的兄弟挡住了整组。修法是把要盖住的元素提到同一个上下文里，或者调整祖先的层级。

### `flex` 和 `grid` 怎么选？`flex: 1` 到底是什么？

- **flex**：一维（一行或一列），擅长「按内容伸缩、对齐、间距」。导航、按钮组、卡片内部排版都用它。
- **grid**：二维（行和列同时定义），擅长「整页分栏、卡片网格」。不需要在子元素上写宽度，`grid-template-columns: repeat(3, 1fr)` 一行搞定。

`flex: 1` 是 `flex-grow: 1; flex-shrink: 1; flex-basis: 0%` 的简写 —— 关键词是 `basis: 0`：**忽略内容原始宽度，按剩余空间均分**。所以两个内容长短不一的 `flex: 1` 元素宽度却相等；如果用 `flex: auto`（`basis: auto`），就会按内容分。

# 工程化与构建（4）

### Vite 为什么比 Webpack 快？

分两段看，别混为一谈：

- **开发阶段**：Webpack 要先把整个依赖图打包成 bundle 再启动 dev server，项目越大启动越慢；Vite **不打包**，直接用浏览器原生 ESM 让浏览器去请求模块，只在第一次遇到裸模块（`import vue from 'vue'`）时用 **esbuild 预构建**成单个文件（顺带把 CJS 转成 ESM、合并成少数请求）。HMR 也是按模块失效，改一个文件只重载那条链。
- **生产构建**：Vite 用 **Rollup**（新版本可选 Rolldown），不是 esbuild —— 因为生产要的是更小的产物和更好的 tree-shaking，而 esbuild 当时的代码分割/压缩策略不够成熟。

一句话答法：**「Vite 快在开发态不打包 + esbuild 预构建，生产态还是打包的，只是换了 Rollup。」** 说成「Vite 打包比 Webpack 快」就错了。

### tree-shaking 生效要满足什么条件？

本质是**静态分析出「导入但没用」的代码并删掉**，所以前提是模块结构能被静态分析：

1. 用 **ESM**（`import`/`export`）。CJS 的 `require` 是运行时求值，分析不了。
2. 生产模式（`mode: production`），dev 下为了调试不摇。
3. 包的 `package.json` 里 `sideEffects: false` 或标出有副作用的文件 —— 否则打包器不敢删（怕删掉「引入即执行」的代码）。
4. 避免 `import * as X from '...'` 这种全量引入，按名字导入。

### 「按需引入」和「代码分割」是一回事吗？

不是。**按需引入**解决的是「一个包只用了一部分，别全打进来」——组件级，比如 Element Plus 只用 5 个组件就别引全量；**代码分割**解决的是「先别加载，用到再加载」——chunk 级，比如路由懒加载。

两个都要做，收益不重叠：按需引入减的是**单个 chunk 的体积**，代码分割减的是**首屏要下载的 chunk 数量**。

按需引入的坑：组件按需了、**样式没按需**（要么配 `unplugin-vue-components` 自动引样式，要么手动引 `style/css`）；另外组件库的 CSS 变量主题要单独覆盖，别指望按需引入自动处理。

### 前端怎么做错误监控和上报？

三处要抓：`window.onerror`（同步运行时错误）、`unhandledrejection`（未处理的 Promise 异常）、资源加载失败（在 `window` 上用 `addEventListener('error', fn, true)` 捕获阶段拿到 `img`/`script` 的失败）。

上报要点：① 采样（不然量大且贵）；② 带 `sourcemap` 映射回源码行（sourcemap 不上传到 CDN，只给监控平台）；③ 做聚合去重（同一个错误按 stack 指纹合并）；④ 敏感信息脱敏。

诚实边界：本站没有做线上监控，只做了 Lighthouse + CI 校验；被问到就说「机制了解，线上没接」。

# 安全与存储（4）

### XSS 有哪几种？怎么防？

- **存储型**：恶意脚本被存进数据库（评论区、昵称），别人一打开就执行 —— 危害最大。
- **反射型**：脚本藏在 URL 参数里，服务端原样拼回 HTML。
- **DOM 型**：前端自己把不可信内容塞进 `innerHTML`，不经过服务端。

防御分三层：① **输出转义**（默认就该是文本，框架的 `{{ }}` / JSX 已经转义）；② **避免危险 API**：`innerHTML` / `v-html` / `dangerouslySetInnerHTML` 只在内容可信时用，必须用时先过一遍白名单净化（DOMPurify）；③ **CSP** 作为兜底，禁掉内联脚本和外部未知域；④ 会话 cookie 加 `HttpOnly`，脚本偷不到。

### CSRF 怎么防？

攻击前提是「浏览器会自动带上 cookie」。所以防线都围绕「证明这个请求是你自愿发的」：

1. **CSRF Token**：服务端下发随机 token，前端放在请求头/表单里，跨站拿不到。
2. **SameSite Cookie**：`Lax` / `Strict` 让跨站请求带不上 cookie（见网络章的补充题）。
3. **校验 `Origin` / `Referer`**：简单粗暴，挡掉大部分。
4. **双提交 Cookie**：cookie 里一份、请求头里一份，服务端比对。

顺带区分：**XSS 是「在别人的页面里执行我的脚本」，CSRF 是「借用户的身份发我的请求」** —— XSS 能直接读页面，CSRF 读不到响应，只能触发动作。

### Cookie、localStorage、sessionStorage、IndexedDB 怎么选？

| | Cookie | localStorage | sessionStorage | IndexedDB |
| --- | --- | --- | --- | --- |
| 容量 | ~4KB | ~5MB | ~5MB | 几百 MB 起 |
| 生命周期 | 可设过期时间 | 永久（手动清） | 关标签页即清 | 永久（手动清） |
| 随请求发送 | **会**（同源请求自动带） | 不会 | 不会 | 不会 |
| 读写 | 同步 | 同步（会阻塞主线程） | 同步 | **异步**（事务） |
| 存什么 | 会话标识、少量状态 | 主题、草稿、轻量配置 | 单次流程的临时状态 | 大量结构化数据、离线缓存 |

选型口诀：**要跟服务端自动走的放 Cookie（且 `HttpOnly`）；轻量、纯前端的放 localStorage；只在本标签页有效的放 sessionStorage；大对象或需要索引查询的放 IndexedDB。**

### 两个标签页之间怎么通信？

1. **`storage` 事件**：A 页写 `localStorage`，B 页收到 `storage` 事件（注意：**同页面自己改自己不会触发**）。最简单，够用。
2. **`BroadcastChannel`**：同源标签页之间广播消息，API 干净，现代浏览器都支持。
3. **`SharedWorker`**：多页面共享一个 worker，适合需要集中管理的场景。
4. **`window.postMessage`**：要拿到对方窗口引用（`window.open` / `iframe`），可跨源但必须校验 `origin`。

真实用途：登录态同步（一个标签页登录/登出，其他标签页跟着变）、主题切换、防止重复提交。本站登录态用 Supabase 的 session 存 localStorage，刷新靠 SDK 恢复 —— 没做多标签页同步，这是个已知边界。

# 链接知识

## **①函数柯里化**

**柯里化**：把一个需要**多个参数**的函数，变成一个**每次只接收一个参数、返回一个新函数**的链式调用方式。每次调用都通过闭包记住已经传入的参数。

```js
// 普通函数：三个参数一起传
function add(a, b, c) {
  return a + b + c
}
add(1, 2, 3) // 6

// 柯里化版本：每次只传一个参数
function curryAdd(a) {
  return function(b) {
    return function(c) {
      return a + b + c
    }
  }
}
curryAdd(1)(2)(3) // 6
```

**原理**：每次返回的新函数，都是一个闭包，记住了之前传进来的参数。最后所有参数凑齐了，才真正执行计算。

**实际价值**：

- **参数复用**：比如封装一个 `double = curryMultiply(2)`，之后调用 `double(5)` 就行。
    
- **延迟执行**：把参数分步传入，最后一步才真正执行。
    
- **函数组合**：在函数式编程中，柯里化让函数更容易组合和复用。
---
## ②Generator 函数和`yield`
简单说，**Generator 是一个可以中途暂停并返回多次值的函数**，`yield` 是它用来“暂停并输出值”的关键字。它曾是异步流程控制的基石，但现代开发中已被 `async/await` 取代
```js
// 注意 function 后面的 * 号
function* myGenerator() {
  yield '你好';  // 第一次暂停，返回 '你好'
  yield '世界';  // 第二次暂停，返回 '世界'
  return '结束';  // 第三次，函数结束，返回 '结束'
}

const gen = myGenerator(); // 调用后，函数体不会执行，返回一个迭代器

console.log(gen.next()); // { value: '你好', done: false }
console.log(gen.next()); // { value: '世界', done: false }
console.log(gen.next()); // { value: '结束', done: true }
console.log(gen.next()); // { value: undefined, done: true }
```
---
## ③useState函数式更新

函数式更新是 `useState` 中一种**依赖前一个状态值来计算新状态**的更新方式。它的核心价值在于：**在多次更新排队或闭包捕获旧值时，依然能拿到最新的状态进行正确更新。**

---
- 对比
```tsx
const [count, setCount] = useState<number>(0)

// 方式一：直接传值
const increment1 = () => {
  setCount(count + 1)          // 使用当前渲染中的 count 值
}

// 方式二：函数式更新
const increment2 = () => {
  setCount(prev => prev + 1)   // prev 是 React 保证的最新值
}
```

两者的区别在于：**直接传值读取的是当前闭包里的 `count`，可能是过期的；函数式更新的 `prev` 永远是 React 内部最新的状态。**

---
- 闭包陷阱
	函数组件每次渲染都会**重新执行整个函数**，产生新的闭包。如果某个回调函数（如事件处理器、`setTimeout`、`useEffect` 中的函数）捕获了某次渲染的 `count` 值，之后状态变了，这个回调里的 `count` 仍然是旧的。这就是**闭包陷阱**。

 场景一：一个事件里连续多次更新
```tsx
const [count, setCount] = useState<number>(0)

function handleClick() {
  // 期望：点击一次，count 加 3
  setCount(count + 1)  // 这三次读取的都是同一个 count（旧值 0）
  setCount(count + 1)  // 结果都是 1
  setCount(count + 1)
}
// 点击一次后，count 只变成 1，而不是 3
```
React 会**批量处理**这些更新，但它们都基于同一个过期闭包里的 `count = 0`，所以结果是 `0 + 1 = 1`。

```tsx
function handleClick() {
  setCount(prev => prev + 1)  // prev 依次为 0, 1, 2
  setCount(prev => prev + 1)  // 最终 count 变成 3
  setCount(prev => prev + 1)
}
```
React 保证每次执行更新函数时，`prev` 都是**最新的状态值**，所以三个更新依次累加，结果正确。

---
 场景二：setTimeout 中的旧值
```tsx
const [count, setCount] = useState<number>(0)

function handleClick() {
  setTimeout(() => {
    setCount(count + 1)  // count 是点击时闭包里的旧值
  }, 1000)
}

// 点击按钮后，count 从 0 变成 1
// 如果在 setTimeout 触发前再次点击，count 仍然只会变成 1
// 因为两次 setTimeout 捕获的 count 都是 0
```

使用函数式更新：
```tsx
setTimeout(() => {
  setCount(prev => prev + 1)  // prev 是触发时最新的值
}, 1000)
```

---
 useEffect 中的闭包陷阱
```tsx
useEffect(() => {
  const timer = setInterval(() => {
    console.log(count)  // 始终打印旧值 0
  }, 1000)
  return () => clearInterval(timer)
}, [])  // 空依赖，只在挂载时执行一次，捕获了初始 count
```

修复方式：要么把 `count` 加入依赖数组，要么使用函数式更新：
```tsx
// 方式一：依赖数组
useEffect(() => {
  const timer = setInterval(() => {
    console.log(count)
  }, 1000)
  return () => clearInterval(timer)
}, [count])

// 方式二：函数式更新（如果只是更新同一个状态）
useEffect(() => {
  const timer = setInterval(() => {
    setCount(prev => prev + 1)
  }, 1000)
  return () => clearInterval(timer)
}, [])
```

---
推荐函数式更新：

| 优势          | 说明                           |
| ----------- | ---------------------------- |
| **正确性**     | 保证拿到的 `prev` 永远是最新值，不受闭包过期影响 |
| **批量更新安全**  | React 18 自动批处理下，多次更新能正确累加    |
| **不依赖外部闭包** | 不需要把状态加入依赖数组，减少心智负担          |
| **适用场景广**   | 事件处理、定时器、订阅、异步回调等            |

---
## ④Zustand 和 Redux 对比

| 对比维度              | Redux                                                          | Zustand                                                 |
| ----------------- | -------------------------------------------------------------- | ------------------------------------------------------- |
| **核心思想**          | 单一 store、不可变数据、纯函数 reducer、派发 action                           | 多 store 或单 store、可变更新（基于 immutable 或 immer）、直接调用 action |
| **样板代码**          | 多（需定义 action types、action creators、reducers、mapStateToProps 等） | 少（直接在 store 里定义状态和修改函数）                                 |
| **状态更新**          | 必须通过 `dispatch(action)` 触发 reducer                             | 直接调用 store 里的函数即可更新状态                                   |
| **异步处理**          | 需要中间件（redux-thunk、redux-saga）                                  | 内置支持，直接写 async 函数                                       |
| **性能优化**          | 需要 `useSelector` + 浅比较、`memo` 等手动优化                            | 内部自动优化，按需订阅，组件状态变化才更新                                   |
| **TypeScript 支持** | 需要额外工具类型，配置较繁琐                                                 | 原生支持，类型推导好                                              |
| **学习曲线**          | 较陡                                                             | 平缓，接近 React Hooks 思维                                    |
| **包体积**           | 较大（核心+中间件+工具）                                                  | 小（约 1KB）                                                |
| **生态**            | 非常成熟，中间件丰富                                                     | 较新，但足够日常使用                                              |

---
优缺点总结：

|库名|优点|缺点|
|---|---|---|
|**Redux**|可预测性强、时间旅行调试、适合大规模复杂状态、生态成熟|样板代码多、学习成本高、异步需中间件、TypeScript 集成复杂|
|**Zustand**|API 简洁、无样板、异步天然支持、类型推导优秀、体积小、性能好|生态不如 Redux 成熟、极端复杂的状态场景（如需要严格单向数据流和可预测性）可能不如 Redux 清晰|

---
**场景区分：**

- **Redux 适合**：
    
    - 大型、复杂的应用，需要严格的可预测状态流和强大中间件支持。
        
    - 团队已经熟悉 Redux，或需要时间旅行调试、日志记录等高级功能。
        
    - 有大量既有 Redux 代码需要维护。
        
- **Zustand 适合**：
    
    - 中小型项目、快速迭代，希望减少样板代码。
        
    - 需要更简洁的 API 和更好的 TypeScript 体验。
        
    - 新项目、追求开发效率和性能。

---
# Node / Express / SQL / Flutter（63 题）

## Node.js（15 题）

#### 1. 事件循环有哪六个阶段？

Node 的事件循环由 libuv 驱动，一轮（tick）固定走六个阶段，顺序不变：

```
┌ timers ────────────┐  setTimeout / setInterval 到期回调
│ pending callbacks  │  上一轮推迟的 I/O 回调（如 TCP 错误）
│ idle, prepare      │  内部使用
│ poll          ★    │  等待并处理 I/O，可能在这里阻塞
│ check              │  setImmediate 回调
└ close callbacks ───┘  socket.on('close') 之类
```

三条规则：

1. 每个阶段有自己的 FIFO 队列，会把该阶段回调**全部执行完**（poll 受系统限制除外）；
2. **阶段切换前**，先清空 `process.nextTick` 队列，再清空 Promise 微任务队列；
3. poll 阶段：如果队列空、且没有待执行的 timer 和 setImmediate，就在这里**阻塞等 I/O**——这就是 Node 不需要线程池等连接的原因。

和浏览器的区别：浏览器是「宏任务 → 微任务 → 渲染」循环；Node 没有渲染步骤，只有这六个阶段，多线程能力也靠 libuv 线程池而不是 JS 多线程。

---
#### 2. `setImmediate`、`setTimeout(0)`、`process.nextTick`、`Promise.then` 的执行顺序？

两种场景，答案相反——这是最高频的坑：

**场景 A：在 I/O 回调里**（如 `fs.readFile` 的回调内）

```
nextTick → Promise → setImmediate → setTimeout(0)
```

`setImmediate` **一定先于** `setTimeout(0)`。因为此刻正处于 poll 阶段，走完 poll 直接进 check；而 timers 要等下一轮。

**场景 B：在主模块顶层**

`setImmediate` 和 `setTimeout(0)` **顺序不确定**，取决于进程启动耗时是否超过 1ms。

`nextTick` 和 `Promise` 两种场景下都稳定在前，且 `nextTick` 永远先于 `Promise`。

---
#### 3. `process.nextTick` 和 `Promise.then` 谁先？为什么会有两个队列？

`nextTick` 先。

Node 里有两个独立队列：

- `process.nextTick` 队列（Node 自己的，不属于 Promise 规范）
- 微任务队列（`Promise.then` / `queueMicrotask`）

每个阶段切换前，**先清空 nextTick 队列，再清空微任务队列**。

风险：`nextTick` 里递归调 `nextTick` 会**饿死事件循环**——内部队列永远清不完，I/O 拿不到执行机会（用 `setImmediate` 才会退让）。文档明确说「用 `setImmediate` 代替递归 `nextTick`」。

---
#### 4. `require` 和 `import` 的本质区别？

| 维度 | `require`（CJS） | `import`（ESM） |
| --- | --- | --- |
| 加载时机 | 运行时、同步阻塞 | 编译期静态解析，提前加载 |
| 位置 | 可以写在 `if` / 函数里 | 只能写在顶层 |
| 拿到的值 | 基本类型是**值的拷贝** | **活的绑定**，原模块变了它也变 |
| 静态分析 | 做不到 | 可以（tree shaking 的前提） |
| 顶层 await | 不支持 | 支持 |

一句话：`require` 是「执行到才加载」，`import` 是「先分析完再执行」。

---
#### 5. ESM 里没有 `__dirname` / `__filename` / `require`，怎么替代？

因为它们来自 CJS 的模块包装函数，ESM 没有那层包装。

```js
import { fileURLToPath } from 'node:url'
import { dirname } from 'node:path'

const __filename = fileURLToPath(import.meta.url)
const __dirname = dirname(__filename)
```

原理：ESM 里当前模块地址在 `import.meta.url`（`file://` 开头的 URL），要先转成本地路径。

另外读 JSON 也不能 `require` 了：要么 `fs.readFileSync` 手动 `JSON.parse`，要么用 `with { type: 'json' }` 导入断言。

---
#### 6. 循环依赖会发生什么？CJS 和 ESM 有什么不同？

**CJS**：A → B → A 时，B 拿到的 A 是**还没执行完的 exports 对象**，可能是 `{}` 或只有部分属性 → 运行时 `undefined` 报错。

**ESM**：因为有 TDZ（暂时性死区），访问还没初始化的绑定**直接抛 ReferenceError**，不会静默变成 `undefined`。

根因：CJS 是边执行边往 `module.exports` 上挂（动态），ESM 是先建好绑定关系再按顺序执行（静态）。

工程做法：不要在模块顶层互相调用，把依赖注入或延迟到函数内部使用。

---
#### 7. 为什么需要 Buffer？它和 `Uint8Array` 是什么关系？

JS 字符串是 UTF-16，处理不了原始字节；而 Node 要读写文件、走 TCP、处理图片音视频，全是二进制。

Buffer 是 Node 的二进制容器：

- 本质是 `Uint8Array` 的子类，所以能直接用数组 API；
- 用**堆外内存**（V8 堆之外），不占 V8 的 GC 压力；
- 小于 4KB 的 Buffer 从内部 8KB 池里切，避免频繁分配小对象。

常用：`Buffer.from('abc')`、`buf.toString('utf8')`、`Buffer.alloc(10)`（清零）vs `Buffer.allocUnsafe(10)`（不清零、更快，但可能读到脏数据）。

---
#### 8. Stream 有哪四种？为什么用它？

四种：

- `Readable`：只读，如 `fs.createReadStream`、HTTP request
- `Writable`：只写，如 `fs.createWriteStream`、HTTP response
- `Duplex`：双工，读写独立，如 TCP socket
- `Transform`：双工 + 读写之间有转换，如 `zlib.createGzip`、`crypto.createCipheriv`

为什么用：**不把整个数据读进内存**。1GB 的文件用 `readFile` 会直接 OOM，用 Stream 只占几十 KB 缓冲区，还能边读边处理（首字节延迟低）。

---
#### 9. 什么是背压（backpressure）？怎么处理？

背压 = 生产速度 > 消费速度时的流量控制。

机制：每个 Stream 有 `highWaterMark`（字节流默认 16KB，对象流默认 16 个）。`write()` 返回 `false` 表示内部缓冲区已满，应该暂停写。

`pipe()` 会自动处理：它监听 `drain` 事件，等消费端腾出空间再继续读。

手写时要：

```js
if (!res.write(chunk)) {
  await once(res, 'drain')
}
```

不处理背压的后果：内存暴涨，最终 OOM。

---
#### 10. `process.env` 用来干什么？有什么安全注意点？

读环境变量，是 12-Factor App 的标准做法——**配置与代码分离**，同一份镜像可以在不同环境跑。

典型：`NODE_ENV` 控制构建和日志级别；`DATABASE_URL`、`API_KEY` 这类密钥。

安全点：

- `.env` 必须进 `.gitignore`，绝不能提交；
- 前端项目只有 `VITE_` / `NEXT_PUBLIC_` 前缀的变量会被打进客户端 bundle，其余**绝不能加前缀**（加了就等于公开）；
- 值都是**字符串**，`process.env.PORT` 拿到的是 `"3000"` 不是 `3000`。

---
#### 11. `process.argv` 是什么？

命令行参数数组：`argv[0]` 是 node 可执行文件路径，`argv[1]` 是脚本路径，`argv[2]` 起才是用户参数。

`process.argv.slice(2)` 拿到干净参数。

但不要手写解析——用 `commander` / `yargs`。手写要处理 `--flag=value`、`--flag value`、短选项合并、默认值、`--help`，很容易出 bug。

---
#### 12. `process.exit()` 有什么坑？

它是**同步强制退出**，立刻终止，不等异步 I/O 完成：

- stdout/stderr 可能没 flush，日志丢失（管道输出时尤其明显）；
- 正在写的文件、正在提交的事务会被截断。

更稳的做法：设 `process.exitCode = 1`，让事件循环自然结束。

只在「必须立刻停」时用 `process.exit()`：启动参数错误、连不上数据库这类场景。

---
#### 13. `require('xxx')` 的完整查找顺序？

1. **内置模块**（`fs`、`path`、`node:xxx`）→ 直接返回，不查 `node_modules`
2. 以 `./`、`../`、`/` 开头 → 按路径找，依次补全 `.js` / `.json` / `.node`
3. 否则按包名查，从当前目录开始**逐级向上**：
   `./node_modules/x` → `../node_modules/x` → … → 根目录 `/node_modules/x` → 全局
4. 找到包目录后，按 `package.json` 的 `exports`（优先）→ `main` → `index.js`

补充：如果 `x` 是个目录，先读它的 `package.json`，没有就找 `index.js`。

---
#### 14. `package.json` 里 `main` / `module` / `exports` 分别给谁用？

- `main`：**CJS 入口**，`require()` 和旧版 Node 读它
- `module`：**ESM 入口**，webpack / Vite 这类打包工具读它（Node 本身不认这个字段）
- `exports`：**条件导出**，现代包的标准做法，按 `import` / `require` / `types` / `browser` 等条件映射

`exports` 最大的坑：一旦声明，包内其他路径就**对外全部封闭**（深层导入报 `ERR_PACKAGE_PATH_NOT_EXPORTED`），要开放子路径必须显式写 `"./sub": "./sub.js"`。

优先级：`exports` > `module` > `main`。

---
#### 15. `require` 有缓存吗？什么时候需要清？

有，`require.cache`，key 是**解析后的绝对路径**（不是 `'./x'` 这个字符串）。

后果：同一模块多次 `require` 只执行一次、返回同一个 `exports` 对象——这就是模块级单例天然成立的原因。

需要清的场景：热更新、测试里改文件后重新加载、常驻进程改配置后重载。

```js
delete require.cache[require.resolve('./config')]
```

注意：只清这一个不会清它依赖的子模块，要递归清。

---
## Express（10 题）

#### 1. 中间件的「洋葱模型」怎么走？

请求按注册顺序**由外向内**穿过中间件，响应按**由内向外**返回。

```
app.use(A)  →  进入 A，调 next()
  app.use(B)  →  进入 B，调 next()
    路由处理  →  生成响应
  ←  B 中 next() 之后的代码
←  A 中 next() 之后的代码
```

典型用途：计时 / 日志

```js
app.use((req, res, next) => {
  const start = Date.now()
  res.on('finish', () => console.log(req.method, req.url, Date.now() - start))
  next()
})
```

关键：`next()` 不是「结束」，是「交给下一个」；`next()` 之后还能写代码。

---
#### 2. `next()`、`next('route')`、`next(err)` 有什么区别？

- `next()`：进入下一个中间件或路由
- `next('route')`：跳过当前路由剩下的 handler，进入**下一个同名路由**
- `next(err)`：跳过所有普通中间件，**直接跳到错误中间件**（4 参数那个）

错误会沿注册顺序往上找最近的错误处理器；一个都没有就用 Express 默认错误处理器（开发环境返回堆栈，生产环境返回 `Internal Server Error`）。

---
#### 3. 错误中间件为什么必须写 4 个参数？

Express 靠 `fn.length === 4` 来识别错误处理器：

```js
app.use((err, req, res, next) => { /* ... */ })
```

为什么这样设计：用参数个数做约定，不需要额外的注册 API。

副作用是**少写一个参数就静默失效**——最常见的坑是写成 `(err, req, res)`，结果错误永远接不到。

另外它必须放在所有路由和普通中间件**之后**。

---
#### 4. Express 5 和 4 最大的差别是什么？

**5.x 里 `async` handler 抛出的错误会自动传给错误中间件；4.x 不会。**

5.x（官方文档明确写「Route handlers and middleware that return a Promise call `next(value)` automatically when they reject or throw」）：

```js
app.get('/user/:id', async (req, res) => {
  const user = await getUserById(req.params.id)  // 抛错 → 自动 next(err)
  res.send(user)
})
```

4.x：rejected promise 没人接 → `unhandledRejection` → 进程可能崩。必须 `try/catch` + `next(err)`，或包一层 `asyncHandler`。

其他差异：`path-to-regexp` 升级（`*` 通配符写法变了）、移除 `res.sendfile` 等废弃 API、`req.query` 改成 getter。

---
#### 5. `req.params` / `req.query` / `req.body` 分别是什么？

- `req.params`：路由占位符。`/user/:id` 请求 `/user/42` → `{ id: '42' }`，**永远是字符串**
- `req.query`：查询串。`?page=2&tag=a` → `{ page: '2', tag: 'a' }`（重复键会变数组）
- `req.body`：请求体。**必须先 `app.use(express.json())`**，否则是 `undefined`

补充：`express.json()` 只解析 `Content-Type: application/json`，默认体积上限 100kb（传大包要调 `limit`）；表单要用 `express.urlencoded()`，文件要用 `multer`。

---
#### 6. `app.use` 和 `app.get` 有什么区别？

- `app.use(path, fn)`：**前缀匹配**，且不限 HTTP 方法；`path` 可省略（默认 `/`）
- `app.get(path, fn)`：**精确匹配**路径 + 只响应 GET

```
app.use('/api', fn)  → /api、/api/users、/api/users/1 全部命中
app.get('/api', fn)  → 只有 /api 命中
```

另一个容易踩的点：`app.use` 里拿到的 `req.url` 会**剥掉挂载前缀**。

---
#### 7. 路由怎么拆分？`Router` 有什么好处？

`express.Router()` 是一个迷你 app，有自己的中间件栈。

```js
// routes/users.js
const router = express.Router()
router.get('/', list)
router.get('/:id', detail)
module.exports = router

// app.js
app.use('/api/users', require('./routes/users'))
```

好处：按业务拆文件；**路由级中间件只作用于这一组**（`router.use(auth)` 只保护这一组路由）。

---
#### 8. `express.json()` 为什么必须放在路由前面？

中间件按注册顺序执行。`express.json()` 的作用是读请求流、解析 JSON、挂到 `req.body`。

放在路由后面：路由执行时 `req.body` 还没被赋值 → `undefined` → 校验直接失败。

正确顺序：

```js
app.use(express.json())     // 1. 先解析
app.use('/api', routes)     // 2. 再用
app.use(errorHandler)       // 3. 最后兜错
```

---
#### 9. 静态资源怎么托管？生产环境还这么用吗？

```js
app.use(express.static('public'))
```

`public/logo.png` 直接通过 `GET /logo.png` 访问；也可以挂前缀 `app.use('/static', express.static('public'))`。

底层是 `serve-static`，自带 ETag / Last-Modified，命中缓存返回 304。

生产环境一般前面还有 Nginx 或 CDN，Express 这层主要在本机部署或小项目里用。注意它是**同步判断文件存在**的，高频访问大目录会有性能问题。

---
#### 10. 404 怎么处理？顺序为什么重要？

在所有路由和普通中间件**之后**加兜底：

```js
app.use((req, res) => {
  res.status(404).json({ msg: 'Not Found' })
})
```

顺序反了会失效：

- 404 兜底放前面 → 所有请求都被它截住，路由永远执行不到
- 错误中间件放前面 → 后面路由出错它接不到

正确顺序：`json 解析` → `静态资源` → `业务路由` → `404 兜底（3 参数）` → `错误中间件（4 参数）`。

---
## SQL（8 题）

#### 1. 为什么索引用 B+ 树，不用 B 树或哈希？

**B+ 树的三个优势**

1. 非叶子节点只存 key、不存数据 → 一个 16KB 页能放几百个 key → **树更矮**（三层可存千万级数据）→ 磁盘 IO 更少
2. 数据全在叶子节点，叶子之间用**双向链表**相连 → 范围查询 / `ORDER BY` 顺着链表扫，不用回上层
3. 每次查询都走到叶子，**IO 次数稳定**，便于预估

**B 树**：非叶子节点也存数据，同样页数能放的 key 更少、树更高；范围查询要在树里上下跳。

**哈希**：等值查询 O(1)，但不支持范围、排序、最左前缀，所以 InnoDB 只把它用于**自适应哈希索引**（内部自动建的），不给用户显式创建。

---
#### 2. 聚集索引和非聚集索引的区别？什么是回表？

InnoDB 里**索引即数据**：

**聚集索引（聚簇索引）**
- 叶子节点存**整行数据**
- 一张表只有一个，通常是主键；没主键用第一个非空唯一索引；都没有则用隐藏的 `row_id`
- 按主键顺序物理存储，所以主键建议用**自增**（避免中间插入导致页分裂）

**非聚集索引（二级索引）**
- 叶子节点存**索引列的值 + 主键值**
- 查非索引列要**回表**：先用二级索引查到主键，再用主键查聚集索引

**覆盖索引**：如果查询要的列全在二级索引里，就不用回表——这是最常用、最便宜的优化手段。

---
#### 3. 哪些情况索引会失效？为什么？

失效的本质：优化器判断「走索引比全表扫更贵」，或者根本用不上索引。

六种常见场景：

1. **列上做运算 / 函数**：`WHERE YEAR(created_at) = 2026` → 改成范围查询 `created_at >= '2026-01-01' AND created_at < '2027-01-01'`
2. **隐式类型转换**：`id` 是 int 却写 `WHERE id = '123'`（等价于对列做 `CAST`）
3. **`LIKE` 前置通配符**：`LIKE '%abc'`（后置可以：`LIKE 'abc%'`）
4. **`OR` 有一边没索引** → 整条退化成全表扫，可改 `UNION`
5. **复合索引不满足最左前缀**
6. **`!=` / `NOT IN` / `IS NOT NULL`** 选择性差时，优化器干脆放弃

排查手段：`EXPLAIN` 看 `key` 是否为 `NULL`、`type` 是否为 `ALL`。

---
#### 4. 复合索引 `(a, b, c)` 能命中哪些查询？范围查询为什么会让后面的列失效？

索引按 `a → b → c` 排序存储。

**能命中**：`a`、`a+b`、`a+b+c`
**不能命中**：`b`、`c`、`b+c`（没从最左开始）

**范围查询会截断**：

```sql
WHERE a = 1 AND b > 2 AND c = 3
```

只能用到 `a` 和 `b`，`c` 用不上。因为 `b > 2` 会命中 `b` 的多个值，而在不同 `b` 之间，`c` 是各自有序、整体无序的，没法再走索引定位。

所以设计复合索引时：**等值条件放前面，范围条件放最后**；`ORDER BY` 的列尽量接在等值条件之后，可以顺带避免额外排序。

---
#### 5. LEFT JOIN 时条件写在 `ON` 和写在 `WHERE` 有什么区别？

- 写 `ON`：只决定**右表哪一行能匹配上**，左表所有行都保留
- 写 `WHERE`：在 JOIN 结果上再过滤，**会把左表不匹配的行也删掉**

例子（要「所有用户 + 他们的已支付订单」）：

```sql
-- ❌ 错的：没订单的用户 o.status 是 NULL，被 WHERE 过滤掉，退化成 INNER JOIN
SELECT * FROM users u
LEFT JOIN orders o ON o.user_id = u.id
WHERE o.status = 'paid'

-- ✅ 对的：条件放 ON 里，左表全保留
SELECT * FROM users u
LEFT JOIN orders o ON o.user_id = u.id AND o.status = 'paid'
```

一句话：**过滤右表条件写 `ON`，过滤左表条件写 `WHERE`。**

---
#### 6. 事务的四个隔离级别分别解决什么问题？

| 级别 | 脏读 | 不可重复读 | 幻读 |
| --- | --- | --- | --- |
| 读未提交 RU | 会 | 会 | 会 |
| 读已提交 RC | 不会 | 会 | 会 |
| 可重复读 RR（InnoDB 默认） | 不会 | 不会 | 标准定义会，InnoDB 用 Next-Key Lock 挡住了 |
| 串行化 | 不会 | 不会 | 不会 |

三种异常的定义：

- **脏读**：读到别人**未提交**的数据（对方回滚就作废了）
- **不可重复读**：同一行两次读到不同值（别人 UPDATE 并提交）
- **幻读**：同一范围两次查，**行数变了**（别人 INSERT 并提交）

实现方式：RC / RR 的普通读靠 **MVCC**（读 undo log 里的历史版本，不加锁）；加锁读（`SELECT ... FOR UPDATE`）和写操作靠**行锁 + 间隙锁**。

---
#### 7. 什么是幻读？InnoDB 具体怎么解决？

幻读：同一事务内两次执行**同一个范围查询**，第二次多出了行。

InnoDB 在 RR 级别下分两种情况解决：

- **快照读**（普通 `SELECT`）：靠 MVCC，读的是事务开始时的快照，新插入的行本来就看不见
- **当前读**（`SELECT ... FOR UPDATE` / `UPDATE` / `DELETE`）：靠 **Next-Key Lock**

`Next-Key Lock` = 记录锁 + 间隙锁（Gap Lock），锁住索引记录**以及记录之间的间隙**，让别人插不进来。

代价：锁的范围大、并发低。所以业务上要尽量避免无索引的范围更新，否则可能退化成锁全表。

---
#### 8. 一条 SQL 很慢，你怎么排查？

四步：

**① `EXPLAIN` 看执行计划**

| 字段 | 关注什么 |
| --- | --- |
| `type` | `ALL` = 全表扫，要优化；`ref` / `range` / `const` 可接受 |
| `key` | 实际用的索引；`NULL` 就是没走索引 |
| `rows` | 预估扫描行数，越大越慢 |
| `Extra` | `Using filesort` / `Using temporary` 都是危险信号 |

**② 对照索引失效的六种场景**（函数、隐式转换、前置通配符、`OR`、最左前缀、`!=`）

**③ 优化手段**：加复合索引、覆盖索引免回表、避免 `SELECT *`、深翻页改用游标（`WHERE id > ? LIMIT 20` 而不是 `LIMIT 100000, 20`）

**④ 还慢就看数据量**：是否需要分区、归档历史数据、读写分离

---
## Flutter / Dart（30 题）

### Dart（10 题）

#### 1. Dart 是什么语言？它和 JavaScript / TypeScript 有什么区别？Flutter 为什么选它？

Dart 是 Google 推出的面向对象、强类型、带空安全的编程语言，语法接近 Java / C# / TS。Flutter 用它写 UI。

和 JS / TS 的主要区别：

| 维度 | Dart | JavaScript / TypeScript |
| --- | --- | --- |
| 运行方式 | JIT（开发）+ AOT（发布编译成机器码） | 浏览器 / Node 里 JIT |
| 类型 | **sound null safety**，编译期保证 | TS 只在编译期检查，运行时类型被抹掉 |
| 并发 | 单线程事件循环 + Isolate（独立内存、消息通信） | 单线程 + Worker / 子进程 |
| 生态 | 主要服务于 Flutter / 服务端 / CLI | 浏览器 + Node 全生态 |

Flutter 选它的原因：

- **AOT 编译**：release 直接生成 ARM/x64 机器码，启动快、性能稳定，不需要 JIT 预热；
- **JIT 支持热重载**：开发时改完代码秒级生效；
- 语言本身带 `async/await`、`Stream`、`Isolate`，和 Flutter 的响应式框架配合紧密；
- Dart 和 Skia/Impeller 引擎同为 Google 自家团队维护，可以一起演进。

补充：Flutter Web 上 Dart 会被编译成 JS（dart2js）或 Wasm（dart2wasm），不是 AOT 原生码。

---
#### 2. JIT 和 AOT 有什么区别？热重载是怎么做到的？

| 模式 | 用在哪 | 特点 |
| --- | --- | --- |
| JIT（Just-In-Time） | `flutter run` / debug | Dart VM 运行时编译、可增量更新代码，**支持热重载**；启动慢、性能略低 |
| AOT（Ahead-Of-Time） | `flutter build` / release | 构建时编译成目标平台机器码，启动快、性能高，不能热更新 |

热重载：Debug 模式下 Dart VM 接收新的 kernel 文件，**替换正在运行的类/函数代码**，然后 Flutter 框架重建 widget 树。

- **热重载（Hot Reload）**：保留 State（输入框内容、导航栈、局部变量都在），只重建 widget；
- **热重启（Hot Restart）**：整个 App 重新启动，State 全部丢失，相当于重开。
- 改了 `initState`、顶层变量、`main`、枚举值这类**不在 build 路径上的东西**，热重载不生效，需要热重启或重新运行。
---
#### 3. `var`、`final`、`const`、`late` 有什么区别？

```dart
var a = 1;            // 类型推断为 int，可以重新赋值
a = 'x';              // ❌ 编译错误：var 一旦推断出类型，就不能换类型
final b = DateTime.now();   // 运行期确定，只能赋值一次
const c = 60;         // 编译期常量，必须用字面量/常量表达式
late String name;     // 延迟初始化，用之前必须赋值
```

- `var` 不等于 `dynamic`：它的类型由首次赋值推断，之后固定；`dynamic` 才会放弃类型检查。
- `final` 是「运行期赋一次值」：`final list = [1]; list.add(2)` ✅（引用不变，内容可变）。
- `const` 是「编译期常量」：要求编译期就能算出来，字面量、`const` 构造的实例都可以；`const list = [1]; list.add(2)` ❌；`const` 对象会被**规范化（canonicalize）**，同样的 `const Point(1, 2)` 指向同一个实例。
- `late`：声明时先不初始化，首次访问前赋值；常见于需要 `context` 才能初始化的字段、或依赖注入。访问未赋值的 `late` 变量会抛 `LateInitializationError`。
---
#### 4. Dart 的空安全（null safety）是怎么工作的？`?`、`!`、`late`、`required` 怎么用？

Dart 2.12 起默认开启 sound null safety：**类型默认为非空**，可空类型必须显式加 `?`。

```dart
String name;          // 不能为 null
String? nickname;     // 可以为 null
void main() {
  print(nickname?.length);      // 安全访问，null 时返回 null
  print(nickname!.length);      // 断言非空，null 会抛 TypeError
  print(nickname ?? '匿名');    // 为空时给默认值
}
```

- `?` 声明可空类型；`?.`、`??`、`??=`、`...?` 都围绕可空做处理；
- `!` 是非空断言：**运行时真的为 null 会抛 `Null check operator used on a null value`**，能不用尽量不用；
- flow analysis：先判断 `if (nickname != null)`，后面就能直接用 `nickname.length`，编译器能看懂；
- `late` 可以声明非空但延后初始化；`required` 用于命名参数必须显式传；
- sound 的意思是：**编译器保证不会出现 null 被当成非空使用**，不是靠运行时兜底。
- 和 TS 的 `strictNullChecks` 相比：TS 的类型只在开发期存在，Dart 的类型和空安全是运行时也需要遵守的。
---
#### 5. Dart 的构造函数有哪些形式？命名构造、工厂构造、`const` 构造、初始化列表？

```dart
class Point {
  final int x, y;

  Point(this.x, this.y);               // 简写构造（自动赋值）
  Point.origin() : x = 0, y = 0;       // 命名构造
  const Point.constant(this.x, this.y); // const 构造：不能有 body，所有字段 final

  factory Point.fromJson(Map<String, dynamic> json) {   // 工厂构造
    return Point(json['x'] as int, json['y'] as int);
  }
}
```

- **命名构造**：`Point.origin()`，一个类可以有多个构造（Dart 不支持构造重载）；
- **初始化列表**：`Foo(int a) : this.a = a;`，在构造函数体执行前给 final 字段赋值；
- **`const` 构造**：所有字段都是 final、构造体内不能有语句；可以构造编译期常量实例，被规范化复用；
- **`factory` 工厂构造**：不创建当前类实例、不能访问 `this`，可以返回子类实例、缓存对象，常用于单例、`fromJson`、不可变对象的复用；
- 还有 `redirecting`（委托给另一个构造）：`Point.alongXAxis(int x) : this(x, 0);`
---
#### 6. `extends`、`implements`、`with`（mixin）有什么区别？

Dart 是**单继承 + 接口 + mixin** 的语言：

```dart
class Animal { void eat() {} }          // 也是隐式接口
abstract class Swimmer { void swim(); }  // 抽象类

mixin CanFly {                          // mixin
  void fly() => print('fly');
}

class Bird extends Animal with CanFly implements Swimmer {
  @override
  void swim() {}
}
```

- `extends`：只能有一个父类，继承实现 + 代码；
- `implements`：**只继承接口**（方法签名），必须实现全部具体方法；Dart 里任何类都可以作为接口被 `implements`；可以 implements 多个；
- `with`：把 mixin 里的方法/字段混入当前类，用来复用代码；mixin 支持 `on` 约束（`mixin M on Animal` 表示只能混入 Animal 及其子类）。
- 多个 mixin 的解析：**按 `with` 的顺序**，后面的覆盖前面的（线性化，类似 Ruby 的模块查找顺序）。
- 对比 Java / TS：Java 用「单继承 + 多接口」，Dart 用「单继承 + 多接口 + mixin」解决代码复用问题；TS 的 mixin 是函数混入，Dart 有专门的 `mixin` 关键字。
---
#### 7. `Future`、`async`/`await` 是怎么工作的？和事件循环什么关系？

Dart 单线程：一个事件循环 + 一个微任务队列。同步代码 → 微任务 → 事件队列。

```dart
Future<void> load() async {
  final data = await fetch();   // 挂起当前函数，让出事件循环
  print(data);                  // 恢复后继续执行
}
```

- `Future` 表示「将来会有一个结果」（≈ Promise），`async` 函数返回 Future；
- `await` 不会阻塞线程，它只是**把当前 async 函数挂起**，把控制权交回事件循环；完成后继续执行，后续代码被调度到微任务里；
- 所以不是「异步 = 多线程」，这和 JS 的思路一样；
- `Future` 状态：未完成 / 完成（值或错误）；`then`、`catchError`、`whenComplete`、`Future.wait`、`Future.any`；
- 常见坑：`async` 函数里用 `forEach` 接异步回调，`await` 等不到——要用 `for...in` 或 `Future.wait([...])`。
---
#### 8. `Stream` 是什么？和 `Future` 有什么区别？

- `Future`：**一次**异步结果（≈ Promise）；
- `Stream`：**多次**异步事件的序列（≈ 可订阅的异步迭代器）。

```dart
Stream<int> countStream() async* {
  for (var i = 0; i < 3; i++) {
    yield i;
    await Future.delayed(const Duration(seconds: 1));
  }
}

countStream().listen((v) => print(v));
// 或者消费：await for (final v in countStream()) { ... }
```

- 订阅：`listen(onData, onError, onDone)`；取消：`subscription.cancel()`；
- 单订阅流（默认）vs 广播流（`StreamController.broadcast()`，可多个监听者）；
- `StreamController`：手动 add / close；`async*` + `yield`：用生成器写法自动得到 Stream；
- 操作符：`map` / `where` / `expand` / `debounce` 等（需要 rxdart 时）；
- 典型场景：WebSocket 实时消息、输入事件、SSE、下载进度。
---
#### 9. Isolate 是什么？和线程有什么区别？什么时候用？

- Dart 的并发单位。每个 Isolate 有**独立的堆内存**、自己的事件循环，互不共享对象；
- 通信只能通过 `SendPort` / `ReceivePort` 传消息（消息会被复制，大块数据可用 `TransferableTypedData` 零拷贝）；
- 因此不能直接共享可变状态，也就不需要锁，不会出现竞态；
- 主 Isolate 负责 UI，**耗时计算（大 JSON 解析、加解密、图片处理）要放到别的 Isolate**，否则 UI 卡顿；用 `Isolate.run()`（Dart 3）或 `compute()`（Flutter 封装，要求参数和函数可被序列化）；
- 和线程的对比：线程共享内存需要同步；Isolate 内存隔离、消息传递。
- 注意：`compute` 的回调顶层函数不能带闭包状态；传不了 `BuildContext` / 自定义闭包。
---
#### 10. `==` 和 `identical()` 有什么区别？为什么重写 `==` 必须同时重写 `hashCode`？

- `identical(a, b)`：判断是不是**同一个对象实例**（同一引用），相当于比较指针；
- `==`：默认行为就是 `identical`，但可以重写来做「值相等」的比较；
- `const` 对象会被规范化：`const Point(1,2)` 和另一个 `const Point(1,2)` 是同一个实例（`identical == true`），所以可以放心用作 `switch` 的值 / Map 的 key。

```dart
class Point {
  final int x, y;
  const Point(this.x, this.y);

  @override
  bool operator ==(Object other) =>
      other is Point && other.x == x && other.y == y;

  @override
  int get hashCode => Object.hash(x, y);
}
```

为什么必须一起重写：`HashMap` / `HashSet` 是**先用 hashCode 找桶、再用 == 比较**。只重写 `==` 不重写 `hashCode` 会导致两个「相等」的对象 hashCode 不同，Set 里出现重复、Map 里查不到。

规则：`a == a` 为 true；a == b 则 b == a；`hashCode` 一致。可变对象不要作为 Map 的 key（改了字段之后哈希就变了）。

---
### Flutter（20 题）

#### 11. Flutter 是什么？为什么性能好？和 React Native / 原生 App 有什么区别？

Flutter 是 Google 的跨平台 UI 框架，一套 Dart 代码跑 Android、iOS、Web、桌面。

- **自绘引擎**：Flutter 不用平台原生控件，而是用 Skia（现在逐步换成 Impeller）直接画到画布上。同一份代码在不同平台长得完全一样；
- **Release 走 AOT**：Dart 编译成 ARM/x64 机器码，启动快；
- **没有 JS Bridge**：React Native 是 JS 写逻辑、通过 bridge 调用原生控件，每次通信要跨线程序列化；Flutter 的 UI 都是 Dart 自己画的，只有调用平台能力（相机、蓝牙）时才走 Platform Channel；
- **渲染管线**：Widget → Element → RenderObject → 布局 → 绘制 → 合成，由引擎每帧驱动。

区别对比：

| | Flutter | React Native | 原生 |
| --- | --- | --- | --- |
| UI 渲染 | 自绘（Skia/Impeller） | 原生控件 | 原生控件 |
| 语言 | Dart | JS/TS | Kotlin/Swift |
| 性能 | 接近原生 | 中等 | 最好 |
| 包体积 | 偏大（带引擎） | 小 | 小 |

缺点：包体积比原生大（release 十几 MB 起步）；部分平台特定控件要自己适配；Web 上首屏要加载 CanvasKit / wasm。

---
#### 12. Flutter 的三棵树是什么？

- **Widget**：UI 的**不可变配置**（≈ React 的 JSX/虚拟 DOM）。`build()` 每次返回新的 Widget 描述，重建非常便宜；
- **Element**：Widget 在树上的实例，持有 State 和 BuildContext，负责管理生命周期和更新（≈ React 的 Fiber）。Widget 变了，Element 通过 `canUpdate` 判断是复用、更新还是重建；
- **RenderObject**：真正负责**布局和绘制**（≈ DOM + 布局引擎）。只有需要重新 layout / paint 的部分才会动。

关系：`Widget → Element → RenderObject`。

`setState` 其实是把 Element 标脏（`markNeedsBuild`），下一帧重建对应的 Widget，diff 之后只更新必要的 RenderObject——所以「Widget 很多」并不等于「性能差」。

---
#### 13. `StatelessWidget` 和 `StatefulWidget` 有什么区别？`State` 的生命周期是什么？

- **StatelessWidget**：无状态，数据来自构造参数 / 父组件 / InheritedWidget；没有 `setState`；
- **StatefulWidget**：不可变的 Widget，状态放在独立的 `State` 对象里；`setState` 触发重建。

`State` 生命周期：

`createState()` → `initState()` → `didChangeDependencies()` → `build()` → `didUpdateWidget()`（父级重建、传入新 Widget 时）→ `deactivate()`（从树里移除时）→ `dispose()`。

- `initState()`：只调用一次，适合初始化 controller、发起第一个 Future（**不能**在这里用 `Theme.of(context)` 等依赖）；
- `didChangeDependencies()`：依赖的 `InheritedWidget`（如 Theme、MediaQuery）变化时调用，**这是用 context 读取依赖的安全位置**；
- `didUpdateWidget()`：父组件重建导致 Widget 更新时；比较新旧 Widget 决定是否要重算；
- `dispose()`：释放 controller、timer、subscription，**否则内存泄漏**。
---
#### 14. `setState` 的原理？为什么不能在 `build` 里调用？异步回调里为什么要判断 `mounted`？

- `setState(fn)` 先执行 `fn()` 修改状态，然后把对应的 Element 标记为 dirty（`markNeedsBuild`），**不会立即重建**，而是等下一帧统一处理；
- 在 `build` 里调用 `setState` → 又会标记需要重建 → 循环，会报错 `setState() or markNeedsBuild() called during build`；
- 不要在 `setState` 的闭包里面写 `await`：异步完成时闭包已经返回了。正确做法是先把异步做完，再 `setState` 更新结果；
- 异步之后 State 可能已经 dispose（页面被 pop、widget 被移除）：调用 `setState` 会报错，用 context 也可能访问已卸载的树 → 用 `if (!mounted) return;` 检查（`context.mounted` 也可以）。

```dart
Future<void> load() async {
  final data = await api.fetch();
  if (!mounted) return;
  setState(() => _data = data);
}
```
---
#### 15. `BuildContext` 是什么？为什么每个 `build` 方法都有一个 `context`？

`BuildContext` 本质上是 **Element 的句柄**，代表当前 Widget 在树中的位置。

- 通过 `context` 可以**向上查找**树上的祖先：`Theme.of(context)`、`MediaQuery.of(context)`、`Navigator.of(context)`、`Provider.of(context)`；
- 位置不同，查到的祖先也不同（作用域）；
- `BuildContext` 绑定在 Element 上，Element 被卸载后 context 就失效；
- 所以在 `initState` 里不能读 `Theme.of(context)`（依赖还没建立），要放到 `didChangeDependencies` 或 `build`；
- 跨 `await` 之后使用 context 前要检查 `context.mounted` / `mounted`。
---
#### 16. `Key` 有什么用？`ValueKey`、`UniqueKey`、`GlobalKey` 有什么区别？

Key 是 Widget 的**身份标识**。同位置、同类型的 Widget 对比时，Dart 靠 Key 判断是「同一个 Widget 的更新」还是「旧的销毁、新建一个」——`Key` 相同才会复用对应的 Element（以及 Element 里的 State）。

典型场景：列表增删 / 重排时，如果子项有状态（输入框、动画），必须给每项一个稳定的 Key，否则状态会「错位」。

- `ValueKey(value)`：根据值判断相等，最常用于列表 `ValueKey(item.id)`；
- `ObjectKey(obj)`：用对象身份作 key；
- `UniqueKey()`：每次构建都是新的，等于告诉框架每次都重新创建（一般用于强制重建）；
- `GlobalKey`：**全局唯一**，可以跨树移动 Element 并保留 State，还能通过 `currentState` / `currentContext` 访问它的状态（如 `GlobalKey<FormState>`、`GlobalKey<NavigatorState>`）。它的成本较高，不要滥用。
---
#### 17. Flutter 的布局模型是什么？「约束下传、尺寸上送」怎么理解？

Flutter 的布局规则只有三条：

1. **约束下传**：父组件把 `BoxConstraints`（minWidth / maxWidth / minHeight / maxHeight）传给子组件；
2. **尺寸上送**：子组件在约束范围内决定自己的大小，并告诉父组件；
3. **父组件决定位置**：子组件不知道自己在哪，父组件负责摆放。

所以不能用 CSS 那种「子组件设置绝对位置 / margin 自动塌陷」的思路来理解；定位要用 `Align`、`Stack` + `Positioned` 等。

常见报错：`Column` 里直接放 `ListView` / `Expanded` 外的大列表，纵向约束是无限的（unbounded height），就会报 `RenderFlex children have non-zero flex but incoming height constraints are unbounded`——需要 `Expanded` / `SizedBox(height: ...)` 限制高度。

---
#### 18. `Row`、`Column`、`Expanded`、`Flexible` 有什么区别？

- `Row` / `Column` 都是 `Flex`：主轴 mainAxis 分别是水平 / 垂直，交叉轴是另一方向；
- `mainAxisAlignment` 管主轴对齐（start/center/end/spaceBetween/spaceAround/spaceEvenly），`crossAxisAlignment` 管交叉轴对齐，`mainAxisSize` 决定是否占满主轴；
- `Expanded` 是 `Flexible(fit: FlexFit.tight)`：**强制**填满分配到的剩余空间；
- `Flexible` 的 fit 是 loose：可以小于分配的空间；
- `flex` 是**按比例分配剩余空间**，不是绝对宽高；
- 子组件超出会 overflow：文本用 `Expanded` + `Text(overflow: TextOverflow.ellipsis)`，多个可换行用 `Wrap`；
- `Spacer()` 本质是一个 Expanded 占位；
- `Expanded` 只能用在 `Row`/`Column`/`Flex` 里。
---
#### 19. `ListView.builder` 为什么比 `Column` 好？和 `SingleChildScrollView` 有什么区别？

- `Column` + `SingleChildScrollView`：**一次性构建所有子项**，长列表会有大量 Widget 和 RenderObject，卡顿、内存高；
- `ListView.builder`：懒构建，只创建**可视区域附近**的项，滑出屏幕的会被回收，适合长列表；
- 常用参数：`itemBuilder`、`itemCount`、`itemExtent`（固定项高时提供可明显提升滚动性能）、`prototypeItem`、`separatorBuilder`（`ListView.separated`）；
- 短列表（十几项）用 `Column` 更简单；
- 不要 `ListView` 套 `ListView` 同方向，会出问题；
- 长列表顶部/底部加 `SliverList` 系列时用 `CustomScrollView`。
---
#### 20. Flutter 的状态管理怎么选？`setState`、`Provider`、`Riverpod`、`Bloc` 有什么区别？

- `setState`：只适合页面内部、小范围的状态（输入、开关、局部 loading）；
- `Provider`：基于 `InheritedWidget`，用 `ChangeNotifier` + `context.watch()`；轻量，适合中小项目；
- `Riverpod`：Provider 的重做版，**不依赖 BuildContext**、编译期安全、支持异步数据（`AsyncValue`）、Provider 可组合、方便测试；目前社区主流推荐；
- `Bloc`：事件驱动 + 状态流（`event → state`），约束强、可预测、方便测试；适合大团队 / 复杂业务，样板代码多一些；
- GetX 这类全家桶 API 简单但耦合重，大项目一般不用。

原则：**状态放在需要它的最近公共祖先**，不是越全局越好；能从 props 传的就不必进全局 store；页面级状态用 `setState` 往往就够了。

---
#### 21. `FutureBuilder` 和 `StreamBuilder` 是干什么的？使用有什么坑？

- 把异步数据的三态（`waiting` / `done` + `hasData` 或 `hasError`）映射成 UI；
- `FutureBuilder(future: ..., builder: (context, snapshot) {...})`；
- `StreamBuilder` 用于持续推送的数据（WebSocket、输入框输入、定时更新）。

**最大坑：`future` 不要在 `build` 里直接写 `FutureBuilder(future: fetch())`**——每次重建都会重新发起请求。应该放在 `initState` / 字段里只创建一次：

```dart
late Future<Post> _future;
@override
void initState() {
  super.initState();
  _future = api.fetchPost();
}
```

- `snapshot.hasError` 要处理；加载中显示 `CircularProgressIndicator`；
- `StreamBuilder` 的 `stream` 同理不要在 build 里新建；
- 复杂页面建议自己用状态对象管理（loading / data / error），而不是全靠 FutureBuilder。
---
#### 22. Flutter 里的路由怎么做？`Navigator`、命名路由、`go_router` 有什么区别？

- **`Navigator`（1.0）**：`Navigator.push(context, MaterialPageRoute(builder: (_) => DetailPage()))`，`pop` 返回；最基础；
- **命名路由**：`routes: {'/': ..., '/detail': ...}`；传参用 `arguments`，类型不安全；
- **Navigator 2.0**（Router / RouteInformationParser / RouterDelegate）：声明式、支持 URL / Deep Link / Web 地址栏，但代码复杂；
- **`go_router`**：官方推荐，声明式路由：路径参数（`/posts/:slug`）、嵌套路由、重定向（登录鉴权）、深链接、Web 地址栏同步；`context.go('/x')`（替换栈）、`context.push('/x')`（压栈）；
- 返回数据：`Navigator.pop(context, result)`，调用方 `await Navigator.push(...)` 拿到结果。
---
#### 23. Platform Channel 是什么？Dart 怎么和原生代码通信？

Flutter 的运行逻辑在 Dart 线程，平台能力（相机、蓝牙、Toast、原生 SDK）在 Android/iOS 侧。两者通过 Platform Channel 通信，**消息编码成二进制在 Dart ↔ 原生之间传递**。

三类通道：

| 通道 | 用途 |
| --- | --- |
| `MethodChannel` | 调原生方法，拿到返回值 / 异常（最常用） |
| `EventChannel` | 原生持续往 Dart 推送事件流（如电量、传感器） |
| `BasicMessageChannel` | 双向消息，可自定义编解码 |

```dart
const channel = MethodChannel('com.example/battery');
final level = await channel.invokeMethod<int>('getBatteryLevel');
```

原生侧：Android 用 `MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "com.example/battery").setMethodCallHandler { call, result -> ... }`；iOS 用 `FlutterMethodChannel`。

注意：调用发生在平台主线程；大数据别走 MethodChannel；插件（package）就是封装好的 Channel；Web 上 Channel 不存在，需要用 JS interop / 平台判断。

---
#### 24. Flutter 里图片是怎么加载和缓存的？要注意什么？

- 常用：`Image.network(url)`、`Image.asset('assets/x.png')`、`Image.memory(...)`；
- 参数：`fit`（BoxFit.cover / contain）、`width` / `height`、`errorBuilder`、`loadingBuilder`；
- 缓存：`Image.network` 内部用 Flutter 的 `ImageCache`（内存 LRU，默认上限 1000 张 / 100MB，可以调）；**没有磁盘缓存**，要磁盘缓存用 `cached_network_image` 这类包；
- 大图解码占内存，用 `cacheWidth` / `cacheHeight` 让解码时就缩放到显示尺寸；
- `precacheImage(provider, context)` 可以提前预加载；
- 资源要按 `2.0x/`、`3.0x/` 目录准备，Flutter 自动按屏幕像素比选；
- `FadeInImage` 做占位图；圆角用 `ClipRRect`。
---
#### 25. GestureDetector 和 InkWell 有什么区别？手势冲突怎么处理？

- `GestureDetector`：包装手势识别（`onTap`、`onDoubleTap`、`onLongPress`、`onPan`、`onScale`），没有视觉反馈；
- `InkWell` / `InkResponse`：Material 风格的水波纹点击（要有 `Material` 祖先）；
- 手势冲突：多个识别器同时竞争时，由 **GestureArena（手势竞技场）** 决定谁赢——通常子组件优先、命中的优先；
- 常见处理：
  - 透明区域点不到：`GestureDetector(behavior: HitTestBehavior.opaque)`；
  - 需要原始指针事件（不参与竞争）：用 `Listener`；
  - 滚动嵌套：`NotificationListener`、`physics: NeverScrollableScrollPhysics()`；
  - 列表项滑动删除用 `Dismissible`；
  - 自定义手势用 `RawGestureDetector` + 自定义 `GestureRecognizer`。
---
#### 26. Flutter 的动画怎么实现？隐式动画和显式动画有什么区别？

- **隐式动画**：`AnimatedContainer`、`AnimatedOpacity`、`AnimatedPadding`、`AnimatedPositioned`、`TweenAnimationBuilder`——改属性值就自动从旧值补间到新值，最省事；`AnimatedSwitcher` 做子组件切换动画；
- **显式动画**：`AnimationController` + `Tween` + `AnimatedBuilder`，可以控制 `forward()` / `reverse()` / `repeat()` / `addListener`；
- `AnimationController` 需要 `vsync`：State 混入 `SingleTickerProviderStateMixin`（多个动画用 `TickerProviderStateMixin`）；
- `CurvedAnimation(parent: controller, curve: Curves.easeOut)` 控制缓动；
- 必须 `dispose()`，否则泄漏 Ticker；
- 组合动画用 `Interval` / `TweenSequence`；
- 性能：动画放在 `RepaintBoundary` 里，避免带动整棵树重绘。
---
#### 27. Flutter 表单和输入怎么做校验？

```dart
final _formKey = GlobalKey<FormState>();

Form(
  key: _formKey,
  child: TextFormField(
    validator: (v) => (v == null || v.isEmpty) ? '请输入' : null,
    decoration: const InputDecoration(labelText: '用户名'),
  ),
)
// 提交时
if (_formKey.currentState!.validate()) { ... }
```

- `TextField` 是基础输入框；`TextFormField` 额外支持 `validator`，配合 `Form` 一起用；
- 表单校验：`FormState.validate()` 会触发所有 `TextFormField` 的 validator，返回 bool；
- `TextEditingController` 控制文本内容（初始值、取值），**记得 dispose**；
- `FocusNode` 控制焦点；
- 键盘：`keyboardType`、`textInputAction`、`inputFormatters`（如 `FilteringTextInputFormatter.digitsOnly` 只输入数字）；
- `autovalidateMode` 控制实时校验时机。
---
#### 28. Flutter 怎么做网络请求？`http` 和 `dio` 有什么区别？

- `http` 包：轻量基础（`get` / `post`），够用但当项目复杂时拦截器、超时、取消要自己封；
- `dio`：功能全——**拦截器**（统一加 token、日志、错误处理）、连接/接收超时、取消（`CancelToken`）、上传进度、FormData、全局配置 `BaseOptions`；
- 典型封装：`Dio(BaseOptions(baseUrl: ..., connectTimeout: ...))` + `InterceptorsWrapper`；
- JSON 解析：`jsonDecode` 得到 `Map`，手动写成模型类；或用 `json_serializable` + `build_runner` 生成 `fromJson` / `toJson`，复杂模型可用 `freezed`；
- 错误要分层处理：网络错误 / 超时 / HTTP 非 2xx / 业务错误码；
- UI 需要 loading / error / empty 三态；
- 放 Repository / Service 层，配合状态管理（Riverpod `AsyncNotifier`、Bloc 等）。
---
#### 29. Flutter 性能优化一般从哪些方面入手？

1. **减少不必要的 rebuild**：多用 `const` 构造函数、把不变的子树拆成独立 Widget；用 `ValueListenableBuilder` / `select` 缩小依赖范围；
2. **build 里别干重活**：不要在 `build` 里做网络请求、排序、正则、创建对象；放到 `initState` 或缓存起来；
3. **列表**：用 `ListView.builder`，固定高度给 `itemExtent`；滚动项用 `RepaintBoundary`；不要 `shrinkWrap: true` + `NeverScrollableScrollPhysics` 嵌套；
4. **重绘**：`RepaintBoundary` 隔离动画/频繁变化区域；`CustomPainter.shouldRepaint` 写对；
5. **图片**：`cacheWidth` / `cacheHeight`、缩略图、`gaplessPlayback`；
6. **计算密集**：放到 Isolate / `compute()`；
7. **测量**：DevTools 的 Performance Overlay、Timeline、frame chart、Memory、`flutter run --profile`；不要用 debug 模式判断性能；`flutter build apk --analyze-size` 看包体积组成。
---
#### 30. Flutter 怎么测试？怎么打包发布？

**测试**：

- 单元测试：`test` 包，`test('xxx', () { expect(...); })`；依赖用 `mocktail` / `mockito` mock；
- Widget 测试：`flutter_test`，`testWidgets('xxx', (tester) async { await tester.pumpWidget(MyApp()); await tester.enterText(find.byType(TextField), 'x'); await tester.tap(find.text('提交')); await tester.pumpAndSettle(); expect(find.text('成功'), findsOneWidget); })`；
- 集成测试：`integration_test`，跑在真机 / 模拟器上，模拟完整用户流程；
- `find.byType` / `find.byKey` / `find.text` 定位元素，`pump()` 推进一帧。

**打包**：

- Android：`flutter build apk`（`--release`），上架用 `flutter build appbundle`；签名配置 `android/key.properties` + `build.gradle`；
- iOS：`flutter build ipa`，需要 Xcode、签名证书和描述文件；
- Web：`flutter build web`（可选 `--wasm`），渲染器 CanvasKit / skwasm；
- 版本号在 `pubspec.yaml` 的 `version: 1.0.0+1`（版本名 + 版本号）；
- 发布前开混淆：`flutter build --obfuscate --split-debug-info=build/symbols`；`--split-per-abi` 减小 APK 体积。
