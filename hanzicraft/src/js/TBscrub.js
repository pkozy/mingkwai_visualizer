var hanzi = require("hanzi");
hanzi.start();

console.log(hanzi.getDecompositionTree('話', 'graphical'))

console.log(hanzi.getDecompositionTree('言', 'graphical'))


console.log(hanzi.decompose('話', 1))
console.log(hanzi.decompose('話', 2))
console.log(hanzi.decompose('話', 3))
console.log(hanzi.decompose('話', 4))

console.log(hanzi.decompose('言', 1))
console.log(hanzi.decompose('言', 2))
console.log(hanzi.decompose('言', 3))
console.log(hanzi.decompose('言', 4))

console.log(hanzi.decompose('舌', 1))
console.log(hanzi.decompose('舌', 2))
console.log(hanzi.decompose('舌', 3))
console.log(hanzi.decompose('舌', 4))


console.log(hanzi.getCharactersWithComponent('㇒'))
