# -*- coding: utf-8 -*-
# **************************************************************************
# *
# * Authors:     you (you@yourinstitution.email)
# *
# * your institution
# *
# * This program is free software; you can redistribute it and/or modify
# * it under the terms of the GNU General Public License as published by
# * the Free Software Foundation; either version 2 of the License, or
# * (at your option) any later version.
# *
# * This program is distributed in the hope that it will be useful,
# * but WITHOUT ANY WARRANTY; without even the implied warranty of
# * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# * GNU General Public License for more details.
# *
# * You should have received a copy of the GNU General Public License
# * along with this program; if not, write to the Free Software
# * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA
# * 02111-1307  USA
# *
# *  All comments concerning this program package may be sent to the
# *  e-mail address 'you@yourinstitution.email'
# *
# **************************************************************************


"""
Describe your python module here:
This module will provide the traditional Hello world example
"""
from pyworkflow.protocol import Protocol, params, Integer
from pyworkflow.utils import Message


class MyPluginPrefixHelloWorld(Protocol):
    """
    This protocol will print hello world in the console
    IMPORTANT: Classes names should be unique, better prefix them
    """

    """
        Hello World Protocol (MyPluginPrefixHelloWorld) — User Manual
            Overview

            This protocol demonstrates a minimal example of a Scipion processing
            workflow. Its main purpose is to show how a protocol can define parameters,
            execute simple operations, and generate outputs. In this example, the
            protocol prints a message to the console multiple times and tracks the
            total number of prints, optionally accumulating counts from previous runs.

            Parameter Definition

            The protocol defines three input parameters. The first, `message`,
            specifies the string to print. The second, `times`, determines how many
            times the message will be printed in the current execution. The third,
            `previousCount`, optionally provides a count from previous runs to
            accumulate total prints. These parameters illustrate how protocols can
            accept user input and manage state across executions.

            Execution Steps

            The protocol executes two main steps. The first, `greetingsStep`,
            iterates over the number of times specified by `times` and prints the
            message to the console. This step shows how user-defined parameters
            directly influence the protocol's behavior.

            The second step, `createOutputStep`, calculates the total count of
            messages printed, combining the current run with any previous counts
            if provided. This demonstrates how protocols can generate outputs
            that can be further used or referenced by other protocols in a workflow.

            Output Management

            The protocol produces a single output named `count` that records the
            cumulative number of printed messages. This output ensures that even
            a simple protocol can interact with Scipion’s workflow management
            system and share results in a reproducible manner.

            Information and Summary

            The `_summary` method provides a concise textual description of the
            protocol’s execution. It reports the message printed and the number
            of times it was printed during the current run. The `_methods` method
            extends this by reporting accumulated counts if previous runs were
            referenced. These functions illustrate how protocols can summarize
            execution for both user feedback and documentation purposes.

            Practical Perspective

            While the protocol’s functionality is minimal, it exemplifies
            fundamental principles of Scipion protocol design: defining parameters,
            performing controlled processing steps, producing outputs, and
            summarizing results. It serves as a template for more complex
            protocols, showing how user input, computation, and output tracking
            can be combined in a clear and structured manner.

            Final Perspective

            This protocol is intended primarily as an educational and testing
            tool. It demonstrates best practices for parameter handling,
            step insertion, output definition, and summary reporting within
            the Scipion environment, providing a foundation for building
            more sophisticated image processing or analysis workflows.
        """
    _label = 'Hello world'

    # -------------------------- DEFINE param functions ----------------------
    def _defineParams(self, form):
        """ Define the input parameters that will be used.
        Params:
            form: this is the form to be populated with sections and params.
        """
        # You need a params to belong to a section:
        form.addSection(label=Message.LABEL_INPUT)
        form.addParam('message', params.StringParam,
                      default='Hello world!',
                      label='Message', important=True,
                      help='What will be printed in the console.')

        form.addParam('times', params.IntParam,
                      default=10,
                      label='Times', important=True,
                      help='Times the message will be printed.')

        form.addParam('previousCount', params.IntParam,
                      default=0,
                      allowsNull=True,
                      label='Previous count',
                      help='Previous count of printed messages',
                      allowsPointers=True)

    # --------------------------- STEPS functions ------------------------------
    def _insertAllSteps(self):
        # Insert processing steps
        self._insertFunctionStep('greetingsStep')
        self._insertFunctionStep('createOutputStep')

    def greetingsStep(self):
        # say what the parameter says!!

        for time in range(0, self.times.get()):
            print(self.message)

    def createOutputStep(self):
        # register how many times the message has been printed
        # Now count will be an accumulated value
        timesPrinted = Integer(self.times.get() + self.previousCount.get())
        self._defineOutputs(count=timesPrinted)

    # --------------------------- INFO functions -----------------------------------
    def _summary(self):
        """ Summarize what the protocol has done"""
        summary = []

        if self.isFinished():
            summary.append("This protocol has printed *%s* %i times." % (self.message, self.times))
        return summary

    def _methods(self):
        methods = []

        if self.isFinished():
            methods.append("%s has been printed in this run %i times." % (self.message, self.times))
            if self.previousCount.hasPointer():
                methods.append("Accumulated count from previous runs were %i."
                               " In total, %s messages has been printed."
                               % (self.previousCount, self.count))
        return methods
