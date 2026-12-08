# Adding tests to your Xcode project

**Framework**: Xcode  
**Role**: Article

Include test targets that build code to test the logic in your functions, check for integration issues, automate UI workflows, and measure performance.

## Overview

When creating a new project in Xcode 16 and later, choose a Testing System from the pop-up menu in the options dialog and let Xcode configure your project with test bundles.

Xcode includes two testing frameworks:

- **[Swift Testing](../Testing/Testing.md)**: A newer, modern testing framework that takes advantage of the powerful and expressive language capabilities of the Swift programming language. Writing tests requires less code to maintain and provides more actionable feedback. Use it for your unit tests and integration tests that call your code directly, and for UI tests that use [XCUIAutomation](../XCUIAutomation/XCUIAutomation.md).
- **[XCTest](../XCTest/XCTest.md)**: A widely used and well established testing framework with support to write unit tests, integration tests, UI tests, and performance tests.

The testing system options are Swift Testing and XCTest. After making a selection, Xcode adds two types of test targets to your project, one for your unit tests with a name ending in “Tests” and one for your UI tests with a name ending in “UITests”. Xcode also creates a folder for both of these targets in the Project navigator, each containing a template file you can use to start writing your first tests. Your testing system choice impacts the primary framework Xcode includes in the file template for unit tests. Previous versions of Xcode included these targets when you enabled the Include Tests option when creating a new project and included file templates that use XCTest.

### Add a new testing target

If you need to add testing to additional targets or have an existing target you want to add tests to:

1. Chose File > New > Target.
2. Type “Test” in the template filter.
3. Select Unit Testing Bundle or UI Testing Bundle.
4. Click Next.
5. Fill out the options.
6. Click Finish.

> **Note**: Swift Testing and XCTest can build from the same test target and coexist inside the same test bundle. If your project already contains a test bundle with unit tests written using XCTest, you don’t need to add a new Unit Testing Bundle to your project to start writing unit test with Swift Testing. You can add additional files to the target using Swift Testing and consider converting your old tests as time allows.

### Write a unit test

To write a test, select a test file from your test target, and choose a type or function to write a unit test for. If you need to add a new test file to your target,  choose File > New > New File From Template, then select Swift Testing Unit Test or XCTest Unit Test to add a test file with the appropriate structure. The test function that implements the unit test has the following three steps, in order:

1. **Arrange** — Create any objects or data structures that the code path you’re exercising uses. Replace complex dependencies with “stubs” that are easy to configure to ensure that tests run quickly and are deterministic. Adopting dependency injection and protocol-oriented programming ensures that relationships between objects in your app are sufficiently flexible to enable substitution of real implementations for stubs.
2. **Act** — Call the method or function that you’re testing, using parameters and properties that you configure in the Arrange phase.
3. **Assert** — Use [Expectations and confirmations](../Testing/expectations.md) in Swift Testing or Test Assertions in [XCTest](../XCTest/XCTest.md) to compare the behavior of the code you exercise in the Act phase with your expectations of what should happen. Any expectation whose condition is false causes a test to fail.

In Swift Testing, Test functions are just ordinary Swift functions that you add the the `Test` attribute to. They can be global functions or methods in a type. You can optionally identify suites, types that contain test functions, by marking them with the `Suite` attribute. You can mark them async or throws, or isolate them to a global actor.

For tests you create with XCTest, create a subclass of [`XCTestCase`](../XCTest/xctestcase.md) to contain test methods. Add a method to your `XCTestCase` subclass that takes no arguments and returns `Void`, giving the method a name that begins with the word “`test`”.

**Swift Testing**:

```swift
struct MyAPITests {
    @Test func myAPIWorks() {
        // Arrange: Create the necessary dependencies.
        // Act: Call myAPIWorks, using the dependencies created above.
        #expect(/* … */, "The function didn't return the expected result")
    }
}
```

**XCTest**:

```swift
class MyAPITests : XCTestCase {
    func testMyAPIWorks() {
        // Arrange: create the necessary dependencies.
        // Act: call my API, using the dependencies created above.
        XCTAssertTrue(/* … */, "The function didn't return the expected result")
    }
}
```

Cover multiple paths and test for each scenario. For example, if a function receives an optional parameter, test the parameter as `nil` and test a non-`nil` value. Identify the boundary cases and logical branches in your code, and write a unit test to cover each combination of these cases. To test multiple paths through a function or method in your project using Swift Testing, implement parameterized test functions. For more information, see [Implementing parameterized tests](../Testing/parameterizedtesting.md). In XCTest, each unit test should assert the expected behavior of a single path through a method or function in your project. To cover multiple paths, write one test for each scenario.

For more information on defining tests using Swift Testing, see [Defining test functions](../Testing/definingtests.md). For more information on defining tests using XCTest, see [Defining Test Cases and Test Methods](../XCTest/defining-test-cases-and-test-methods.md).

> **Note**: The Swift access control model prevents an external entity from accessing anything declared as internal. To access items declared as internal from your test code, compile the module your test code needs to access with [Enable Testability](./build-settings-reference.md#Enable-Testability) and add the `@testable` attribute to the import statement for the module. For more information, see [Access Control](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/accesscontrol/#Access-Levels-for-Unit-Test-Targets).

### Write an integration test

Integration tests look very similar to unit tests, use the same APIs, and follow the same Arrange-Act-Assert pattern. The difference between a unit test and an integration test is one of scale. While a unit test covers a very small part of your app’s logic, an integration test examines the behavior of a larger subsystem, or combination of classes and functions. In the Arrange step of an integration test, widen the scope of real project code that’s under test, using fewer stub objects.

Rather than trying to cover every different condition or boundary case as with unit tests, use integration tests to assert that components work together to achieve app goals in important situations. Examples include testing that a value received from a controller is stored in the model correctly, and that an error produced by a network request gets passed to and presented by the user interface.

### Write a UI test

UI tests work in a different way from unit and integration tests. The UI test template for new files contains the common starting points for UI tests. You implement the UI tests for your app using Swift Testing and [XCUIAutomation](../XCUIAutomation/XCUIAutomation.md). Rather than executing your app’s code directly, they use the app’s user-interface controls to determine whether the user can complete a specific task using the app.

Create UI tests to verify that the app can accomplish a tasks in response to user interactions, and that bugs haven’t been introduced that break the behavior of UI controls. UI tests that replicate real user activities provide confidence that the app can be used for its intended task. A UI test for a document-based app might verify that the user can create a new document, edit its content, then delete the document.

To create a UI test in a function marked with `@Test`, record your interaction with the app using the Record UI Test feature in Xcode. Design UI tests to replicate the most critical workflows that would affect users if they broke, and to replay reported bugs to avoid regressions.

![Image showing the Record UI Tests button in Xcode.](https://developer.apple.com/tutorials/images/com.apple.Xcode/adding-tests-to-your-xcode-project-ui-record@2x.png)

When recording a workflow that exercises the functionality you’re testing, use the test assertion functions to ensure that the final state of the UI is what you’d expect, given the actions performed during the recorded interaction.

```swift
import Testing
import XCUIAutomation

@MainActor
struct MyUITests {
    let app = XCUIApplication()

    // UI tests must launch the app that they test. Do this in init to ensure that the app launches for each test.
    init() {
        app.launch()
    }

    @Test
    func addition() throws {
        // Perform UI actions to accomplish a task.
        // Check the expected state UI value.
        let value = try #require(app.<ui_type>[<ui_identifier>].value as? String)
        #expect(value == /* … */, "The function didn't return the expected result")
    }
}
```

Most of [XCUIAutomation](../XCUIAutomation/XCUIAutomation.md) requires a main actor, so mark UI test suites or functions with `@MainActor`. Xcode runs UI tests serially. If an XCUIAutomation operation fails, for example because an element doesn’t exist, the test ends immediately and Xcode relaunches the test runner to run the remaining tests. Relaunching reinitializes global values, which can repeat their side effects.

> **Note**: You can still write UI tests using XCTest in a subclass of [`XCTestCase`](../XCTest/xctestcase.md). Existing XCTest UI tests and Swift Testing tests continue to work in the same UI test bundle.

Where UI tests imitate complex workflows with multiple distinct steps, use [`XCTActivity`](../XCTest/xctactivity.md) to organize and name the shared steps. Create helper methods to share implementations of activities that you use in multiple tests.

### Write a performance test

Write performance tests to gather information on time taken, memory used, or data written, during the execution of a region of code. XCTest runs your code multiple times, measuring the requested metrics. You can set a baseline expectation for the metric, and if the measured value is significantly worse than the baseline, XCTest reports a test failure.

To test time taken by your code, call [`measure(_:)`](../XCTest/xctestcase/measure%28_%29.md) inside your test method, and run your app’s code inside the block argument to `measure(_:)`. To measure performance using other metrics, including memory use and amount of data written to disk, call [`measure(metrics:block:)`](../XCTest/xctestcase/measure%28metrics,block%29.md).

```swift
class PerformanceTests : XCTestCase {
    func testCodeIsFastEnough() {
        self.measure() {
          // Place performance-sensitive code here.
        }
    }
}
```

## See Also

### Test development
- [Updating your existing codebase to accommodate unit tests](./updating-your-existing-codebase-to-accommodate-unit-tests.md)
  Remove coupling between components to increase test coverage and reliability.
- [Determining how much code your tests cover](./determining-how-much-code-your-tests-cover.md)
  Use code coverage to focus new test development on areas that lack adequate testing.
- [Improving code assessment by organizing tests into test plans](./organizing-tests-to-improve-feedback.md)
  Control the information you receive from your tests at different stages in the software engineering process by creating and configuring test plans.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project)*