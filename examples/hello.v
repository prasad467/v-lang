class Person {

    name := ""

    age := 0

    func init(name, age) {

        self.name := name

        self.age := age
    }
}

person := Person("Vara", 19)

say(person)
say(person.name)
say(person.age)