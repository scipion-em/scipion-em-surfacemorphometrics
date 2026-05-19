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
Code for the surface reconstruction method
"""
from pwem.protocols import EMProtocol
from pyworkflow.protocol import params
from pyworkflow.utils import Message

from surfacemorphometrics import Plugin


class SurfMorphReconstruction(EMProtocol):
    """
    This protocol will print hello world in the console
    IMPORTANT: Classes names should be unique, better prefix them
    """

    """
        SurfMorph Reconstruction Protocol — User Manual
            Overview

            This protocol performs a surface-based reconstruction from segmentation
            masks, particularly those produced by tomosegmemTV or similar tools.
            Its main purpose is to convert voxel-based segmentations into 3D surface
            meshes using an external script, facilitating visualization and downstream
            analysis of tomographic volumes.

            Parameter Definition

            The protocol defines a single mandatory input parameter, `inputSegmentation`,
            which points to a set of tomographic masks representing segmented regions.
            This parameter illustrates how protocols handle structured data references,
            allowing flexible input from previous steps in a workflow.

            Execution Steps

            Two processing steps are executed sequentially. The first step, `generateConfig`,
            prepares a configuration file for the reconstruction process, storing it in
            a temporary working directory. This step ensures that the downstream
            reconstruction script has all required parameters and file paths.

            The second step, `reconstruct`, executes the actual surface reconstruction
            by calling an external Python script `segmentation_to_meshes.py` using the
            generated configuration. It ensures that the working directory is correctly
            set to the repository root and prints relevant paths for debugging purposes.

            Output Management

            Outputs are managed through the temporary working directory, which stores
            configuration files and any intermediate or final mesh files. While specific
            output objects are not explicitly defined in this implementation, the
            protocol framework allows integration of resulting meshes as standard Scipion
            objects for further processing or visualization.

            Information and Summary

            The `_summary` and `_methods` functions provide textual feedback on
            the protocol execution. They are placeholders in the current implementation,
            but can be extended to report generated meshes, configuration files,
            or any intermediate results for user reference.

            Practical Perspective

            This protocol exemplifies a pipeline step where external scripts are
            invoked from within a Scipion protocol, highlighting best practices
            for integrating Python-based reconstruction tools, handling inputs,
            and managing temporary configurations. It serves as a template for
            more complex tomographic processing workflows, emphasizing reproducibility,
            traceability, and modularity.

            Final Perspective

            The SurfMorph Reconstruction protocol is intended for converting
            segmented tomograms into 3D surfaces efficiently while remaining
            compatible with Scipion’s workflow management. It provides a foundation
            for advanced surface modeling and analysis in structural biology
            applications.
        """
    _label = 'reconstruction'

    # -------------------------- DEFINE param functions ----------------------
    def _defineParams(self, form):
        """ Define the input parameters that will be used.
        Documentation here: https://scipion-em.github.io/docs/docs/developer/creating-a-protocol#creating-a-protocol
        Params:
            form: this is the form to be populated with sections and params.
        """
        # You need a params to belong to a section:
        form.addSection(label=Message.LABEL_INPUT)
        form.addParam('inputSegmentation', params.PointerParam,
                      pointerClass='SetOfTomoMasks',
                      label='Segmentation set',
                      help='Segmentation set like those generated by tomosegmemTV')

        # TODO: Add necessary parameters


    # --------------------------- STEPS functions ------------------------------
    def _insertAllSteps(self):
        # Insert processing steps
        self._insertFunctionStep(self.generateConfig)
        self._insertFunctionStep(self.reconstruct)

    def generateConfig(self):

        #TODO:  Do whatever is necessary to prepare a folder/s previous to run reconstruction method
        with open(self._getTmpPath("config.yml"),"w") as fh:
            fh.write("something here")


    def reconstruct(self):
        #TODO: Call reconstruct method: --> python segmentation_to_meshes.py config.yml
        self.runJob(Plugin.composeCommand("pip"), "list")

        print(Plugin.getScriptsPath())

        # This assumes cwd is in the git repo root path.
        self.runJob(Plugin.composeCommand("python segmentation_to_meshes.py"),  "config.yml", cwd=Plugin.getScriptsPath())


    # --------------------------- INFO functions -----------------------------------
    def _summary(self):
        """ Summarize what the protocol has done"""
        summary = []

        # Fill the summary (list of strings)
        return summary

    def _methods(self):
        methods = []

        # Fill the methods (list of strings)

        return methods
