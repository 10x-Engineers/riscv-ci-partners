# Compute Instances in Cloud-V

This page lists the compute instances available to the users in Cloud-V along with their specifications. 

Each instance type shown below may represent one or more instances in actual deployment. The number of instances per type depends on system requirements and scaling configurations.  

**Clock Frequency** is the highest clock the board's firmware and kernel let its cores run at, where that is known, and otherwise the chip maker's rated maximum. It can be below the chip's headline figure: SiFive's boot loader sets the HiFive Unleashed's cores to 1 GHz, although the FU540 is rated up to 1.5 GHz.

**Core count** and **memory** are those of the whole board. An SSH environment gets a part of them: see [Cores, memory and hardware](ssh_environments.md#cores-memory-and-hardware).

**Profile** is the RISC-V profile the chip's maker says it meets. Every instance supports at least RV64GC.

The **complete ISA string** is what each instance's Linux kernel reports in `/proc/cpuinfo`. A kernel lists only extensions it can name and that its device tree describes or implies, so some strings leave out extensions the chip has: for example Zicbop on the Orange Pi RV2, Banana Pi F3 and Milk-V Jupiter, Zfh on the Milk-V Pioneer Box, and named features of the RVA22 and RVA23 profiles such as Za64rs and Ziccrse.
  



<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem;">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: StarFive VisionFive 1</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1 GHz</p>
  <p><strong>Core Count:</strong> 2</p>
  <p><strong>Memory:</strong> 8 GB LPDDR4</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdc_zicntr_zicsr_zifencei_zihpm
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/visionfive1.jpg" alt="StarFive VisionFive 1" style="max-width: 100%; border-radius: 6px; margin-left: -100px;margin-top: 50px;">
</div>
</div>

<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: -50px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Milk-V Megrez</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1.8 GHz</p>
  <p><strong>Core Count:</strong> 4</p>
  <p><strong>Memory:</strong> 32 GB LPDDR5</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Hypervisor + Bit manipulation</p>
<p><strong>Note:</strong> Its SiFive P550 cores implement a pre-ratification draft of the hypervisor extension (v0.6): KVM works on Milk-V's RockOS image, whose kernel is patched for these cores. Bit manipulation is Zba and Zbb only, without Zbs, so code built for Zbs or for the RVA22 profile can stop with an illegal-instruction error.</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdch_zicntr_zicsr_zifencei_zihpm_zba_zbb_sscofpmf
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/megrez_03.jpg" alt="Milk-V Megrez" style="max-width: 90%; border-radius: 6px; margin-left: -90px;margin-top: 10px;">
</div>
</div>

<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: -50px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Orange Pi RV2</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1.6 GHz</p>
  <p><strong>Core Count:</strong> 8</p>
  <p><strong>Memory:</strong> 8 GB LPDDR4X</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p><strong>Profile:</strong> RVA22</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Vector (RVV 1.0) + Bit manipulation</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdcv_zicbom_zicboz_zicntr_zicond_zicsr_zifencei_zihintpause_zihpm_zfh_zfhmin_zca_zcd_zba_zbb_zbc_zbs_zkt_zve32f_zve32x_zve64d_zve64f_zve64x_zvfh_zvfhmin_zvkt_sscofpmf_sstc_svinval_svnapot_svpbmt

      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/orangepirv2.png" alt="Orange Pi RV2" style="max-width: 100%; border-radius: 6px; margin-left: -100px;margin-top: 10px;">
</div>
</div>

<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem;">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: StarFive VisionFive 2</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1.5 GHz</p>
  <p><strong>Core Count:</strong> 4</p>
  <p><strong>Memory:</strong> 8 GB LPDDR4</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Bit manipulation</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdc_zicntr_zicsr_zifencei_zihpm_zba_zbb
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/visionfive-2.jpg" alt="StarFive VisionFive 2" style="max-width: 100%; border-radius: 6px; margin-left: -100px;margin-top: 50px;">
</div>
</div>


<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem;">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: SiFive HiFive Unleashed</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1 GHz</p>
  <p><strong>Core Count:</strong> 4</p>
  <p><strong>Memory:</strong> 8 GB DDR4</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdc_zicntr_zicsr_zifencei_zihpm
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/hifive-unleashed.jpg" alt="SiFive HiFive Unleashed" style="max-width: 115%; border-radius: 6px; margin-left: -120px;margin-top: 50px;">
</div>
</div>




<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: 100px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Banana Pi F3</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1.6 GHz</p>
  <p><strong>Core Count:</strong> 8</p>
  <p><strong>Memory:</strong> 4/16 GB LPDDR4X</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p><strong>Profile:</strong> RVA22</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Vector (RVV 1.0) + Bit manipulation</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdcv_zicbom_zicboz_zicntr_zicond_zicsr_zifencei_zihintpause_zihpm_zfh_zfhmin_zca_zcd_zba_zbb_zbc_zbs_zkt_zve32f_zve32x_zve64d_zve64f_zve64x_zvfh_zvfhmin_zvkt_sscofpmf_sstc_svinval_svnapot_svpbmt
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/bpif3.jpg" alt="Banana Pi F3" style="max-width: 130%; border-radius: 6px; margin-left: -150px;margin-top: -70px;">
</div>
</div>


<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: -50px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Milk-V Jupiter</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 1.6 GHz</p>
  <p><strong>Core Count:</strong> 8</p>
  <p><strong>Memory:</strong> 16 GB LPDDR4X</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p><strong>Profile:</strong> RVA22</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Vector (RVV 1.0) + Bit manipulation</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdcv_zicbom_zicboz_zicntr_zicond_zicsr_zifencei_zihintpause_zihpm_zfh_zfhmin_zca_zcd_zba_zbb_zbc_zbs_zkt_zve32f_zve32x_zve64d_zve64f_zve64x_zvfh_zvfhmin_zvkt_sscofpmf_sstc_svinval_svnapot_svpbmt
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/milkv_jupiter.jpg" alt="Milk-V Jupiter" style="max-width: 100%; border-radius: 6px; margin-left: -100px;margin-top: 10px;">
</div>
</div>

<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: -50px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Milk-V Jupiter 2</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 2.15 GHz (X100 cores), 1.8 GHz (A100 AI cores)</p>
  <p><strong>Core Count:</strong> 8 X100 cores (plus 8 A100 AI cores)</p>
  <p><strong>Memory:</strong> 32 GB LPDDR5</p>
  <p><strong>Type:</strong> Physical Board</p>
  <p><strong>Profile:</strong> RVA23</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Hypervisor + Vector (RVV 1.0) + Bit manipulation + Cryptography</p>
<p><strong>Note:</strong> The profile, extensions and complete ISA string are those of the X100 cores, where programs run by default. The A100 AI cores have no hypervisor extension and use 1024-bit vectors instead of 256-bit. They are currently not enabled for CI jobs or SSH environments.</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdcvh_zicbom_zicbop_zicboz_zicntr_zicond_zicsr_zifencei_zihintntl_zihintpause_zihpm_zimop_zaamo_zalrsc_zawrs_zfa_zfbfmin_zfh_zfhmin_zca_zcb_zcd_zcmop_zba_zbb_zbc_zbs_zkt_zvbb_zvbc_zve32f_zve32x_zve64d_zve64f_zve64x_zvfbfmin_zvfbfwma_zvfh_zvfhmin_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvkt_smaia_smstateen_ssaia_sscofpmf_ssnpm_sstc_svade_svinval_svnapot_svpbmt_sdtrig
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/milkv_jupiter2.jpg" alt="Milk-V Jupiter 2" style="max-width: 90%; border-radius: 6px; margin-left: -100px;margin-top: 10px;">
</div>
</div>

<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: 100px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: Milk-V Pioneer Box</h3>
  <p><strong>Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (per core):</strong> 2 GHz</p>
  <p><strong>Core Count:</strong> 64</p>
  <p><strong>Memory:</strong> 128 GB DDR4</p>
  <p><strong>Type:</strong> Desktop Computer</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + T-Head Vector (XTheadVector, draft RVV 0.7.1)</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdc_zicntr_zicsr_zifencei_zihpm_xtheadvector
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/pioneer.jpg" alt="Milk-V Pioneer Box" style="max-width: 170%; border-radius: 6px; margin-left: -200px;margin-top: 10px;">
</div>
</div>


<a id="qemu-system-riscv64"></a>
<div style="display: flex; align-items: flex-start; gap: 2rem; margin-bottom: 2rem; margin-top: 100px">

<div style="flex: 2;line-height: 1.2;">
  <h3>Compute Instance: QEMU System riscv64</h3>
  <p><strong>Host Architecture:</strong> x86_64</p>
  <p><strong>Host CPU:</strong> Intel(R) Xeon(R) Gold 6138</p>
  <p><strong>Emulated Architecture:</strong> riscv64</p>
  <p><strong>Clock Frequency (host):</strong> 2 GHz</p>
  <p><strong>Core Count:</strong> 12</p>
  <p><strong>Memory:</strong> 6 GB</p>
  <p><strong>QEMU Version:</strong> 10.0.0</p>
  <p><strong>QEMU OS:</strong> Ubuntu 24.04 LTS</p>
  <p><strong>Type:</strong> Emulated RISC-V 64-bit</p>
  <p style="word-break: break-word; white-space: normal;">
<p><strong>ISA Extensions:</strong> Standard + Privilege + Hypervisor + Bit manipulation + Cryptography</p>
<p><strong>Note:</strong> This VM runs without the V (vector) extension, and QEMU 10.0.0 then keeps the vector unit switched off, so no vector instruction can run and the zv* entries in its complete ISA string cannot be used.</p>
    <details style="max-width: 600px;">
      <summary>Show complete ISA string</summary>
      <p style="word-break: break-word; margin-top: 0.5rem;">
        rv64imafdch_zicbom_zicboz_zicntr_zicond_zicsr_zifencei_zihintntl_zihintpause_zihpm_zacas_zfa_zfh_zfhmin_zba_zbb_zbc_zbkb_zbkc_zbkx_zbs_zknd_zkne_zknh_zkr_zkt_zksed_zksh_ztso_zvbb_zvbc_zvfh_zvfhmin_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_smaia_smstateen_ssaia_sscofpmf_sstc_svinval_svnapot_svpbmt
      </p>
    </details>
</div>

<div style="flex: 1;">
  <img src="../doc_images/qemu.png" alt="QEMU System riscv64" style="max-width: 100%; border-radius: 6px; margin-left: -100px;margin-top: 100px;">
</div>
</div>