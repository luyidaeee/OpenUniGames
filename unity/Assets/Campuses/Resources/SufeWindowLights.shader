Shader "Foldbook/SufeWindowLights"
{
    Properties {
        _MainTex("Windows", 2D)="black" {}
        _Extent("Facade",Vector)=(0,0,1,1)
        _Cursor("Cursor",Float)=-1
    }
    SubShader
    {
        Tags { "Queue"="Transparent" "RenderType"="Transparent" }
        Pass
        {
            Blend SrcAlpha OneMinusSrcAlpha
            ZWrite Off
            Cull Back
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            float4 _MainTex_TexelSize, _Extent;
            float _Evening, _Cursor;
            struct Out { float4 pos:SV_POSITION; float2 cell:TEXCOORD0; };
            Out vert(float4 vertex:POSITION)
            {
                Out o;
                o.pos=UnityObjectToClipPos(vertex);
                o.cell=(vertex.xy-_Extent.xy)/_Extent.zw*_MainTex_TexelSize.zw;
                return o;
            }
            half4 frag(Out i):SV_Target
            {
                float2 index=floor(i.cell);
                float2 p=abs(frac(i.cell)-float2(.5,.557));
                float2 fw=max(fwidth(i.cell)*.69,.003);
                half lit=tex2D(_MainTex,(index+.5)*_MainTex_TexelSize.xy).r;
                float2 pane=1-smoothstep(float2(.332,.236)-fw,float2(.332,.236)+fw,p);
                half glass=pane.x*pane.y;
                half mullion=.67+.33*smoothstep(.005,.028+fw.x,p.x);
                half halo=exp2(-dot(p,p)*9);
                half3 color=lerp(half3(.042,.078,.15),half3(1,.855,.51)*mullion+half3(.19,.134,.21)*halo,lit);
                half opacity=lerp(.59*glass,saturate(glass+.45*halo),lit);
                float cell=index.x+(_MainTex_TexelSize.w-1-index.y)*_MainTex_TexelSize.z;
                if(abs(cell-_Cursor)<.25 && max(p.x,p.y)>.395) return half4(.41,1,.92,.97);
                return half4(color,opacity*smoothstep(.35,.94,_Evening));
            }
            ENDCG
        }
    }
}

